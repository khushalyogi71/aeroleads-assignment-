require_relative "boot"

require "rails/all"

Bundler.require(*Rails.groups)

module Autodialer
  class Application < Rails::Application
    config.load_defaults 7.1
    config.autoload_lib(ignore: %w(assets tasks))
    
    # Enable background jobs
    config.active_job.queue_adapter = :sidekiq
    
    # Timezone
    config.time_zone = 'UTC'
    
    # Generators
    config.generators do |g|
      g.test_framework :rspec
      g.factory_bot dir: 'spec/factories'
    end
  end
end
