import psycopg2

connection = psycopg2.connect(
    host="localhost",
    dbname="DataBase",
    user="postgres",
    password='2007',
    port=5432
)

cursor = connection.cursor()
logined = None


def create_tables():
    cursor.execute("""
    
        CREATE TABLE IF NOT EXISTS users(
            id SERIAL PRIMARY KEY,
            username VARCHAR(100),
            pasword VARCHAR(100) NOT NULL
        );

        CREATE TABLE IF NOT EXISTS profile(
            id SERIAL PRIMARY KEY,
            user_id INT  REFERENCES users(id),
            fullname VARCHAR(100),
            bio TEXT,
            avatar VARCHAR(255)
        );

        CREATE TABLE IF NOT EXISTS posts(
            id SERIAL PRIMARY KEY,
            title VARCHAR(200),
            owner INT REFERENCES users(id),
            file VARCHAR(255),
            cr_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            description TEXT
        );

        CREATE TABLE IF NOT EXISTS likes(
            id SERIAL PRIMARY KEY,
            user_id INT REFERENCES users(id) ,
            post_id INT REFERENCES posts(id) ,
            cr_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS comments(
            id SERIAL PRIMARY KEY,
            user_id INT REFERENCES users(id) ,
            post_id INT REFERENCES posts(id) ,
            comment_text TEXT,
            cr_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS follow(
            id SERIAL PRIMARY KEY,
            follower INT REFERENCES users(id) ,
            following INT REFERENCES users(id) ,
            cr_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS chat(
            id SERIAL PRIMARY KEY,
            user_1 INT REFERENCES users(id) ,
            user_2 INT REFERENCES users(id) ,
            cr_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS message(
            id SERIAL PRIMARY KEY,
            user_id INT REFERENCES users(id) ,
            chat_id INT REFERENCES chat(id) ,
            message TEXT,
            cr_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS saved(
            id SERIAL PRIMARY KEY,
            user_id INT REFERENCES users(id) ,
            post_id INT REFERENCES posts(id),
            cr_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

    """)

    connection.commit()
    print("All tables created!")
    
class usere:
    def __init__(self,id,username,pasword):
        self.id = id
        self.username = username
        self.pasword = pasword
        
class usermanager:
    def register(self,username,pasword):
        cursor.execute(
            'insert into users(username,pasword) values(%s,%s)',
            (username,pasword)
        )
        connection.commit()
        print('saved')
        return
    print('no register')
    
    def login(self,username,pasword):
        global logined
        cursor.execute(
            'select * from users where username = %s and pasword = %s',
            (username,pasword)
        )
        user = cursor.fetchone()
        if user:
            logined = usere(*user)
            print('welcome', logined.username)
            return
        print('no logined')

        
    def logaut(self):
        global logined
        logined = None
        
        
class postword:
    def create_profile(self,user_id,fullname,bio,avatar):
        cursor.execute(
            'insert into profile(user_id,fullname,bio,avatar) values(%s,%s,%s,%s)',
            (user_id,fullname,bio,avatar)
        )
        connection.commit()
        print('add porofali')
        return
    print('not profile')
    def my_profile(self,user_id):
        cursor.execute('''
                       select users.username, profile.fullname,profile.bio,profile.avatar from profile join users on profile.user_id = users.id
                       where profile.user_id = %s''',
                       (user_id,)
                       )
        profile = cursor.fetchone()
        for i in profile:
            print(i)
            
        
    def get_users(self):
        cursor.execute('SELECT * FROM users')
        users = cursor.fetchall()
        
        for i in users:
            print(i)
            
    def follow_user(self, user_id):
        cursor.execute(
            '''
            insert into follow(follower, following)
            values(%s, %s)
            ''',
            (logined.id, user_id)
        )
        connection.commit()
        print("Successfully followed!")
        
    def get_followers(self, user_id):
        cursor.execute(
            'select users.id,users.username from follow join users on follow.follower = users.id where follow.following = %s',
            (user_id,)
        )
        
        followers = cursor.fetchall()
        if followers:
            for i in followers:
                print(i)
        else:
            print('no foloving')
            
    def get_following(self,user_id):
        cursor.execute(
            'select user_id,users.username from follow join users on follow.following = users.id where follow.follower = %s',
            (user_id,)
        )
        user = cursor.fetchall()
        if user:
            for i in user:
                print(i)    
        else:
            print('no folower')
            
    def add_post(self,title,owner,file,description):
        cursor.execute(
            'insert into posts(title,owner,file,description) values(%s,%s,%s,%s)',
            (title,owner,file,description)
        )
        connection.commit()
        print('add posts')
        
        
    def all_posts(self):
        cursor.execute(
            'select * from posts'
        )
        post = cursor.fetchall()
        if post:
            for i in post:
                print(i)
                
    def like_post(self,user_id,post_id):
        cursor.execute(
            'insert into likes(user_id,post_id) values(%s,%s)',
            (user_id, post_id)
        )
        connection.commit()
        print('saved')
    def my_liked_posts(self,user_id):
        cursor.execute(
            '''select posts.id posts.title,posts.fiel,posts.description posts.cr_at from likes
        join posts on likes.post_id = posts.id
        where likes.user_id = %s'''
        (user_id)
        )
        like = cursor.fetchall()
        for i in like:
            print(i)
        
        
create_tables()
manager = usermanager()
instagram = postword()
while True:
    if not logined:
        print('''
            1.register
            2.login
            3.exit
            ''')
        n = int(input('input  '))
        if n == 1:
            manager.register(input('username '),input('pasword '))
        elif n == 2:
            manager.login(input('username '),input('pasword '))
        elif n == 3:
            print('good buy')
            break
        else:
            print('wrong number')
    else:
        print('''
              1.create_profile
              2.пy_profile
              3.get_users,
              4.follow_user
              5.get_followers
              6.get_following
              7.add_post
              8.oll_post
              9.like_post
              10.my_liked_posts
              11,logaut
              ''')
        n = int(input('input '))
        if n == 1:
            instagram.create_profile(int(input('user_id ')),input('fullname '), input('bio '),input('avatar '))
        elif n == 2:
            instagram.my_profile(int(input('uder_id = ')))
        elif n == 3:
            instagram.get_users()
        elif n == 4:
            instagram.follow_user(int(input('user_id ')))
        elif n == 5:
            instagram.get_followers(int(input('users_id ')))
        elif n == 6:
            instagram.get_following(int(input('folowing ')))
        elif n == 7:
            instagram.add_post(input('title'),int(input('owner ')),input('file '),input('description '))
        elif n == 8:
            instagram.all_posts()
        elif n == 9:
            instagram.like_post(int(input('user_id ')),int(input('post_id ')))
        elif n == 10:
            instagram.my_liked_posts(int(input('user_id')))
        elif n == 11:
            print('logaut')
            manager.logaut()
        else:
            print('wrong number')
            
        
        