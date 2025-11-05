#!/usr/bin/env ruby
# frozen_string_literal: true

require 'sinatra'
require 'sqlite3'
require 'kramdown'

# Simple Sinatra app to display blog posts
class BlogApp < Sinatra::Base
  set :public_folder, File.dirname(__FILE__) + '/public'
  set :views, File.dirname(__FILE__) + '/views'
  
  configure do
    DB_PATH = 'blog.db'
  end
  
  get '/' do
    @posts = get_all_posts
    erb :index
  end
  
  get '/blog' do
    @posts = get_all_posts
    erb :blog_index
  end
  
  get '/blog/:slug' do
    @post = get_post_by_slug(params[:slug])
    if @post
      erb :post
    else
      status 404
      erb :not_found
    end
  end
  
  get '/api/posts' do
    content_type :json
    posts = get_all_posts.map do |post|
      {
        id: post[0],
        title: post[1],
        slug: post[2],
        created_at: post[3]
      }
    end
    posts.to_json
  end
  
  get '/api/posts/:slug' do
    content_type :json
    post = get_post_by_slug(params[:slug])
    if post
      {
        id: post[0],
        title: post[1],
        content: post[2],
        slug: post[3],
        created_at: post[4]
      }.to_json
    else
      status 404
      { error: 'Post not found' }.to_json
    end
  end
  
  private
  
  def get_db
    SQLite3::Database.new(DB_PATH)
  end
  
  def get_all_posts
    db = get_db
    db.execute("SELECT id, title, slug, created_at FROM posts ORDER BY created_at DESC")
  ensure
    db.close if db
  end
  
  def get_post_by_slug(slug)
    db = get_db
    result = db.execute("SELECT id, title, content, slug, created_at FROM posts WHERE slug = ?", [slug]).first
    result
  ensure
    db.close if db
  end
end

BlogApp.run! if __FILE__ == $0
