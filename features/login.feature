Feature: Login de usuarios

  Scenario: Login exitoso

    Given que el usuario abre la página de SauceDemo
    When ingresa un usuario válido
    And ingresa una contraseña válida
    And presiona el botón Login
    Then debería visualizar la página del inventario