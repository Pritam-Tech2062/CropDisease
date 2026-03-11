<?php include ('server.php') ?>
<html>
<head>
      <meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>HTML Login Form</title>
      <link rel="stylesheet" href="register.css">
</head>

<body>
      <div class="main">
            <h1>AgroHelp</h1>
            <h3>Please enter your registration credentials</h3>
            <?php include('errors.php'); ?>
            <form action="register.php" method="post">
                  <label for="username">
                        Username:
                  </label>
                  <input type="text" 
                         id="username" 
                         name="username" 
                         placeholder="Enter your Username" required>
                  <label for="email">
                        Email:
                  </label>
                  <input type="email" 
                         id="email" 
                         name="email" 
                         placeholder="Enter your Email Address" required>

                  <label for="password_1">
                        Password:
                  </label>
                  <input type="password"
                         id="password_1" 
                         name="password_1"
                         placeholder="Enter your Password" required>

                    <label for="password_2">
                             Confirm Password:
                      </label>
                      <input type="password"
                             id="password_2" 
                             name="password_2"
                             placeholder="Enter your Password" required>       

                  <div class="wrap">
                        <button type="submit" name="register">
                             Submit
                        </button>
                  </div>
            </form>
            <p>Already registered?
                  <a href="login.html"
                     style="text-decoration: none;">
                        Sign in
                  </a>
            </p>
      </div>
</body>

</html>