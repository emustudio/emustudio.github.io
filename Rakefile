# frozen_string_literal: true

require 'fileutils'
require 'cgi'
require 'set'
require 'uri'

# Reference-style link names that intentionally don't need {:target="_blank"}
# (internal anchors / kramdown reference definitions)
LINK_REF_EXCLUSIONS = %w[instantiation initialization memoryBanks ssem-mem].freeze

DOC_SOURCE_DIR  = '_documentation'
DOC_OUTPUT_DIR  = 'documentation'
DOC_SUBSITES    = %w[user developer].freeze

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def find_files(dir, extension)
  Dir.glob(File.join(dir, '**', "*.#{extension}"))
end

def report_problems(description, problems)
  if problems.empty?
    puts "  ✓ #{description}: OK"
  else
    puts "  ✗ #{description}: #{problems.size} problem(s) found"
    problems.each { |p| puts "    #{p}" }
  end
  problems
end

def run_or_fail(cmd)
  puts "  → #{cmd}"
  system(cmd) || abort("Command failed: #{cmd}")
end

# ---------------------------------------------------------------------------
# Lint tasks  (namespace :lint)
# ---------------------------------------------------------------------------

namespace :lint do
  desc 'Check that every computer guide has an overview, software guide, and automation guide'
  task :computer_pages do
    computer_dirs = Dir.glob(File.join(DOC_SOURCE_DIR, 'user', '_doc', '*/')).reject do |dir|
      %w[application introduction].include?(File.basename(dir))
    end
    problems = computer_dirs.flat_map do |dir|
      %w[index.md software.md automation.md].filter_map do |name|
        path = File.join(dir, name)
        "Missing #{path}" unless File.file?(path)
      end
    end
    abort 'Lint computer_pages failed' unless report_problems('computer_pages', problems).empty?
  end

  desc 'Run Vale on both guides or on one guide (user or developer)'
  task :prose, [:guide] do |_task, args|
    guides = args[:guide] ? [args[:guide]] : DOC_SUBSITES
    unless (guides - DOC_SUBSITES).empty? && args.extras.empty?
      abort 'Choose user or developer, or omit the guide to lint both.'
    end

    sh 'vale', '--no-global', '--config=.vale.ini', '--glob=**/*.md',
       *guides.map { |guide| File.join(DOC_SOURCE_DIR, guide) }
  end

  desc 'Check that reference-style links in docs have {:target="_blank"}'
  task :target_blank do
    puts 'Lint: checking {:target="_blank"} on reference-style links …'
    # Pattern: whitespace, then [text][ref] NOT followed by {
    pattern = /\s\[[^\]]*\]\[[^\]]*\][^{]/
    exclusion_pattern = LINK_REF_EXCLUSIONS.map { |e| Regexp.escape("[#{e}]") }.join('|')

    problems = []
    find_files(DOC_SOURCE_DIR, 'md').each do |file|
      File.readlines(file, encoding: 'utf-8').each_with_index do |line, idx|
        next unless line.match?(pattern)
        next if line.match?(/#{exclusion_pattern}/)

        problems << "#{file}:#{idx + 1}: #{line.strip}"
      end
    end

    report_problems('target_blank', problems)
    abort 'Lint target_blank failed' unless problems.empty?
  end

  desc 'Check that no unreplaced {imagepath} remains in generated HTML'
  task :imagepath do
    puts 'Lint: checking for unreplaced {imagepath} in generated HTML …'

    problems = []
    find_files(DOC_OUTPUT_DIR, 'html').each do |file|
      File.readlines(file, encoding: 'utf-8').each_with_index do |line, idx|
        problems << "#{file}:#{idx + 1}: #{line.strip}" if line.include?('{imagepath}')
      end
    end

    report_problems('imagepath', problems)
    abort 'Lint imagepath failed' unless problems.empty?
  end

  desc 'Check internal links with fragments in generated HTML'
  task :rendered_fragments do
    puts 'Lint: checking rendered link fragments …'

    site_root = '_site'
    site_url = 'https://www.emustudio.net'
    hosts = %w[www.emustudio.net emustudio.net emustudio.github.io]
    pages = find_files(site_root, 'html').to_h { |file| [file, File.read(file, encoding: 'utf-8')] }
    abort 'Build the root site before checking rendered links' if pages.empty?

    id_pattern = /<[a-z][^>]*?\sid\s*=\s*["']([^"']+)["']/i
    name_pattern = /<a\b[^>]*?\sname\s*=\s*["']([^"']+)["']/i
    link_pattern = /<a\b[^>]*?\shref\s*=\s*["']([^"']*#[^"']+)["']/i
    anchors = pages.transform_values do |html|
      (html.scan(id_pattern) + html.scan(name_pattern)).flatten.map { |value| CGI.unescapeHTML(value) }.to_set
    end

    problems = []
    pages.each do |file, html|
      source_url = "#{site_url}/#{file.delete_prefix("#{site_root}/")}"
      html.scan(link_pattern).flatten.uniq.each do |href|
        begin
          url = URI.join(source_url, CGI.unescapeHTML(href))
        rescue URI::InvalidURIError
          problems << "#{file}: invalid link '#{href}'"
          next
        end
        next unless url.is_a?(URI::HTTP) && hosts.include?(url.host)

        fragment = URI::RFC2396_PARSER.unescape(url.fragment)
        next if fragment.start_with?(':~:text=')

        path = File.join(site_root, URI::RFC2396_PARSER.unescape(url.path))
        target = [path, File.join(path, 'index.html'), "#{path}.html"].find { |candidate| File.file?(candidate) }
        if target.nil? || (anchors.key?(target) && !anchors[target].include?(fragment))
          problems << "#{file}: missing target for '#{href}'"
        end
      end
    end

    report_problems('rendered_fragments', problems)
    abort 'Lint rendered_fragments failed' unless problems.empty?
  end

  desc 'Check that site.baseurl usage is always followed by /'
  task :baseurl_slash do
    puts 'Lint: checking baseurl ends with slash …'

    # Match href="{{ site.baseurl }}X" where X is NOT / or {
    pattern = /href=["']?\{\{\s*site\.baseurl\s*\}\}[^\/{]/
    exclude_dirs = %w[_posts _site documentation _documentation vendor .bundle .git]

    problems = []
    Dir.glob('**/*.{html,md}').each do |file|
      next if exclude_dirs.any? { |d| file.start_with?(d) }

      File.readlines(file, encoding: 'utf-8').each_with_index do |line, idx|
        problems << "#{file}:#{idx + 1}: #{line.strip}" if line.match?(pattern)
      end
    end

    report_problems('baseurl_slash', problems)
    abort 'Lint baseurl_slash failed' unless problems.empty?
  end

  desc 'Check for accidental spaces between link and {:target="_blank"}'
  task :link_spaces do
    puts 'Lint: checking for accidental spaces before {:target="_blank"} …'

    pattern = /\s\{:target="_blank"\}/
    exclude_dirs = %w[_site vendor .bundle .git Rakefile]

    problems = []
    Dir.glob('**/*.{html,md}').each do |file|
      next if exclude_dirs.any? { |d| file.start_with?(d) }
      # Skip this Rakefile and build scripts (they mention the pattern literally)
      next if file == 'Rakefile' || file.end_with?('build.sh')

      File.readlines(file, encoding: 'utf-8').each_with_index do |line, idx|
        problems << "#{file}:#{idx + 1}: #{line.strip}" if line.match?(pattern)
      end
    end

    report_problems('link_spaces', problems)
    abort 'Lint link_spaces failed' unless problems.empty?
  end

  desc 'Check for broken internal markdown links (files that do not exist)'
  task :broken_links do
    puts 'Lint: checking for broken internal markdown links …'

    # Matches [text](relative-path) — ignores http/https/mailto/anchor-only links
    link_pattern = %r{\[([^\]]*)\]\((?!https?://)(?!mailto:)(?!#)([^)]+)\)}

    problems = []
    find_files(DOC_SOURCE_DIR, 'md').each do |file|
      dir = File.dirname(file)
      fence = nil
      File.readlines(file, encoding: 'utf-8').each_with_index do |line, idx|
        # Ignore the contents of fenced examples, not just their delimiters.
        if fence
          fence = nil if line.match?(/\A {0,3}#{Regexp.escape(fence[0])}{#{fence.length},}\s*\z/)
          next
        end
        if (opening = line.match(/\A {0,3}(`{3,}|~{3,})/))
          fence = opening[1]
          next
        end
        # Skip if the match is inside backtick-delimited inline code
        code_stripped = line.gsub(/`[^`]*`/, '')

        code_stripped.scan(link_pattern) do |_text, href|
          # Strip anchor and query string
          path = href.split('#').first.split('?').first
          next if path.nil? || path.empty?
          next if path.start_with?('/') # absolute site paths resolved at build time
          next if path.start_with?('{') # liquid/variable paths
          # Skip purely numeric "paths" — usually false positives from code snippets
          next if path.match?(/\A\d+\z/)

          target = File.join(dir, path)
          problems << "#{file}:#{idx + 1}: broken link to '#{path}'" unless File.exist?(target)
        end
      end
    end

    report_problems('broken_links', problems)
    abort 'Lint broken_links failed' unless problems.empty?
  end
end

desc 'Run all pre-build lint checks'
task lint: %w[lint:target_blank lint:link_spaces lint:baseurl_slash lint:broken_links lint:computer_pages]

desc 'Run all post-build lint checks'
task 'lint:post_build': %w[lint:imagepath lint:rendered_fragments]

# ---------------------------------------------------------------------------
# Build tasks  (namespace :build)
# ---------------------------------------------------------------------------

namespace :build do
  desc 'Regenerate the developer context catalog from an installed emuStudio distribution'
  task :context_catalog, [:distribution] do |_task, args|
    distribution = args[:distribution] || '../emuStudio/application/build/install/emuStudio'
    script = File.expand_path('scripts/generate-context-catalog.py')
    catalog = IO.popen(['python3', script, distribution], &:read)
    abort 'Context catalog generation failed' unless $?.success?
    destination = File.join(DOC_SOURCE_DIR, 'developer', '_data')
    FileUtils.mkdir_p(destination)
    File.write(File.join(destination, 'context_catalog.json'), catalog)
  end

  desc 'Regenerate the bundled emuLib API reference (optional emuLib checkout path)'
  task :api, [:emulib_dir] do |_task, args|
    emulib_dir = File.expand_path(args[:emulib_dir] || '../emuLib')
    destination = File.expand_path('_documentation/developer/emulib_javadoc')
    Dir.chdir(emulib_dir) { run_or_fail 'sh gradlew javadoc' }
    generated = File.join(emulib_dir, 'build/docs/javadoc')
    abort "Missing generated API reference: #{generated}" unless File.file?(File.join(generated, 'index.html'))
    stylesheet = 'resource-files/stylesheet.css'
    abort "Missing Javadoc stylesheet: #{stylesheet}" unless File.file?(File.join(generated, stylesheet))
    overrides = File.binread('_documentation/developer/_includes/emulib-javadoc.css')

    FileUtils.rm_rf(destination)
    FileUtils.cp_r(generated, destination)
    File.open(File.join(destination, stylesheet), 'ab') { |file| file.write("\n" + overrides) }
    # Javadoc emits trailing whitespace in HTML and bundled license notices.
    # Normalize it during import so the generated tree passes git diff --check.
    text_files = find_files(destination, 'html') +
                 Dir.glob(File.join(destination, 'legal', '*')).select { |file| File.file?(file) }
    text_files.each do |file|
      text = File.binread(file)
      File.binwrite(file, text.gsub(/[ \t]+$/, ''))
    end
  end

  desc 'Build documentation sub-sites (user & developer)'
  task :docs do
    puts 'Building documentation sub-sites …'
    DOC_SUBSITES.each do |subsite|
      dir = File.join(DOC_SOURCE_DIR, subsite)
      unless File.directory?(dir)
        puts "  ⚠ Skipping #{dir} (not found)"
        next
      end

      puts "  Building #{subsite} documentation …"
      Dir.chdir(dir) do
        Bundler.with_unbundled_env do
          run_or_fail 'bundle install --quiet'
          run_or_fail 'JEKYLL_ENV=production bundle exec jekyll build'
        end
      end
    end
  end

  desc 'Build the root Jekyll site'
  task :site do
    puts 'Building root site …'
    run_or_fail 'JEKYLL_ENV=production bundle exec jekyll build --verbose'
  end
end

desc 'Full production build: lint → clean → build docs → build site → post-build lint'
task build: %w[lint clean build:docs build:site lint:post_build] do
  puts
  puts '✓ Build completed successfully!'
end

# ---------------------------------------------------------------------------
# Clean / Serve
# ---------------------------------------------------------------------------

desc 'Delete generated sites and Jekyll caches'
task :clean do
  puts 'Cleaning …'
  FileUtils.rm_rf(DOC_OUTPUT_DIR)
  system 'bundle exec jekyll clean'
  puts '  ✓ Clean complete'
end

desc 'Start the local Jekyll dev server (http://localhost:4000/)'
task serve: 'build:docs' do
  puts 'Starting development server …'
  exec 'bundle exec jekyll serve --livereload'
end

# ---------------------------------------------------------------------------
# Default
# ---------------------------------------------------------------------------

task default: :build
