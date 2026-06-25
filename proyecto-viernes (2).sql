-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 22-06-2026 a las 21:42:45
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `proyecto-viernes`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add record', 7, 'add_record'),
(26, 'Can change record', 7, 'change_record'),
(27, 'Can delete record', 7, 'delete_record'),
(28, 'Can view record', 7, 'view_record'),
(29, 'Can add historial lona', 8, 'add_historiallona'),
(30, 'Can change historial lona', 8, 'change_historiallona'),
(31, 'Can delete historial lona', 8, 'delete_historiallona'),
(32, 'Can view historial lona', 8, 'view_historiallona');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$600000$9RnDBhneKtCdYIqbIZM1hN$1CPjla5iLkhFXMm+uZENqyW7+qSmnnpoa1VPTOKxyio=', '2026-06-12 21:40:31.734823', 1, 'Migui', '', '', 'miguelito3er@gmail.com', 1, 1, '2026-05-08 21:21:31.522521'),
(5, 'pbkdf2_sha256$600000$K59NqozgUzLHAFBTnjiwdj$BXvUIx0/C5k+ZNwRe1jrryTHZWamp97GrtYrVdIYzIM=', '2026-06-19 21:32:29.128022', 1, 'JeffreyLindo', 'lord', 'lord', 'jeffrey232008suarez@gmail.com', 1, 1, '2026-06-19 17:19:29.771850'),
(6, 'pbkdf2_sha256$600000$HmBAXV3kyksrRhSkpQdzdl$61Vn62KXQbCIYHIgfLxom2rGFvrGEF9JwpHUvrQshQk=', '2026-06-19 20:21:21.917513', 0, 'fdssdfds', 'dfsdfsfds', 'dfsdfsfds', 'evelyn@gmail.com', 0, 1, '2026-06-19 20:21:20.734305');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(6, 'sessions', 'session'),
(8, 'website', 'historiallona'),
(7, 'website', 'record');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-05-08 21:14:12.107812'),
(2, 'auth', '0001_initial', '2026-05-08 21:14:12.420910'),
(3, 'admin', '0001_initial', '2026-05-08 21:14:12.492323'),
(4, 'admin', '0002_logentry_remove_auto_add', '2026-05-08 21:14:12.497495'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2026-05-08 21:14:12.501601'),
(6, 'contenttypes', '0002_remove_content_type_name', '2026-05-08 21:14:12.537306'),
(7, 'auth', '0002_alter_permission_name_max_length', '2026-05-08 21:14:12.564877'),
(8, 'auth', '0003_alter_user_email_max_length', '2026-05-08 21:14:12.572652'),
(9, 'auth', '0004_alter_user_username_opts', '2026-05-08 21:14:12.577822'),
(10, 'auth', '0005_alter_user_last_login_null', '2026-05-08 21:14:12.618950'),
(11, 'auth', '0006_require_contenttypes_0002', '2026-05-08 21:14:12.622042'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2026-05-08 21:14:12.641191'),
(13, 'auth', '0008_alter_user_username_max_length', '2026-05-08 21:14:12.650940'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2026-05-08 21:14:12.659303'),
(15, 'auth', '0010_alter_group_name_max_length', '2026-05-08 21:14:12.668113'),
(16, 'auth', '0011_update_proxy_permissions', '2026-05-08 21:14:12.674748'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2026-05-08 21:14:12.681557'),
(18, 'sessions', '0001_initial', '2026-05-08 21:14:12.702769'),
(19, 'website', '0001_initial', '2026-06-12 20:31:15.976888'),
(20, 'website', '0002_historiallona', '2026-06-19 18:50:31.053995');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('9rwy7mcqqjuiiegtxn4vysg5tm8m5b0c', '.eJxVjMsOwiAQRf-FtSFACzN16d5vIAMzSNXQpI-V8d-1SRe6veec-1KRtrXGbZE5jqzOyqrT75YoP6TtgO_UbpPOU1vnMeld0Qdd9HVieV4O9--g0lK_tTcSDMggriNMgmaAMnhABykXtrnDABiw5NAhhsxEvTUOwPUsNnlW7w_UkTeS:1wY9c7:BvAipb-VyTXX40vfv3mJ9F0ZsCpd_OtKBkhT3114ZlM', '2026-06-26 21:40:31.745797'),
('j6mnp65wqe6ssmj4zqpba6s38n53d4gd', '.eJxVjMsOwiAQRf-FtSFACzN16d5vIAMzSNXQpI-V8d-1SRe6veec-1KRtrXGbZE5jqzOyqrT75YoP6TtgO_UbpPOU1vnMeld0Qdd9HVieV4O9--g0lK_tTcSDMggriNMgmaAMnhABykXtrnDABiw5NAhhsxEvTUOwPUsNnlW7w_UkTeS:1wQUOi:m_smTr0gVg8FLlZFeXh0EW6dsy9TUU3p7PyvQQJZus4', '2026-06-05 18:15:00.864444'),
('zkocf948bu7pbehu75t79mtaif6szfv7', '.eJxVjLsOwjAMAP_FM4qcEMelIzvfUDlOQgsokfqYEP-OKnWA9e50bxhkW8dhW_I8TAl6IDj9sij6zHUX6SH13oy2us5TNHtiDruYW0v5dT3av8Eoywg9iDpE65TZI5eMF8tUQu6CSsqhBI_Oio1EXEpgxLPXLiQiF6lTRg-fL86yNw8:1wagpB:cfbP3RmZCvul4O0pdWdYG4rYA3fdYb-Ow3bPacjVLO0', '2026-07-03 21:32:29.162511');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `website_historiallona`
--

CREATE TABLE `website_historiallona` (
  `id` bigint(20) NOT NULL,
  `lona_id` int(11) NOT NULL,
  `orden_item_id` int(11) DEFAULT NULL,
  `accion` varchar(20) NOT NULL,
  `talla` varchar(10) DEFAULT NULL,
  `cantidad_cambio` int(11) DEFAULT NULL,
  `cantidad_restante` int(11) DEFAULT NULL,
  `snapshot_json` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`snapshot_json`)),
  `notas` longtext DEFAULT NULL,
  `creado_en` datetime(6) NOT NULL,
  `creado_por_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `website_historiallona`
--

INSERT INTO `website_historiallona` (`id`, `lona_id`, `orden_item_id`, `accion`, `talla`, `cantidad_cambio`, `cantidad_restante`, `snapshot_json`, `notas`, `creado_en`, `creado_por_id`) VALUES
(1, 1, 1, 'ingreso', 'xs', 80, 100, NULL, 'prueba', '2026-06-19 20:04:28.060427', 5);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `website_record`
--

CREATE TABLE `website_record` (
  `id` bigint(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `first_name` varchar(50) NOT NULL,
  `last_name` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone_number` varchar(15) NOT NULL,
  `address` varchar(100) NOT NULL,
  `city` varchar(50) NOT NULL,
  `state` varchar(50) NOT NULL,
  `zip_code` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `website_record`
--

INSERT INTO `website_record` (`id`, `created_at`, `first_name`, `last_name`, `email`, `phone_number`, `address`, `city`, `state`, `zip_code`) VALUES
(1, '2026-06-12 21:30:28.195781', 'Jeffrey', 'Suarez', 'jefry@gmail.com', '3016358566', 'calle 56a #39-27', 'Medellín', 'Antioquia', '050001'),
(2, '2026-06-12 21:42:07.444897', 'Gabo', 'chota', 'chota@gmail.com', '3015589531', 'carrea 17c 46-86', 'Medellín', 'Antioquia', '050001'),
(3, '2026-06-19 20:21:21.413780', 'dfsdfsfds', 'dfsdfsfds', 'evelyn@gmail.com', '2343234', 'dsdfds', 'fsdsfd', 'dfsds', 'fsdf');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indices de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indices de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indices de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indices de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indices de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indices de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indices de la tabla `website_historiallona`
--
ALTER TABLE `website_historiallona`
  ADD PRIMARY KEY (`id`),
  ADD KEY `website_historiallona_creado_por_id_41888784_fk_auth_user_id` (`creado_por_id`);

--
-- Indices de la tabla `website_record`
--
ALTER TABLE `website_record`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=33;

--
-- AUTO_INCREMENT de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT de la tabla `website_historiallona`
--
ALTER TABLE `website_historiallona`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `website_record`
--
ALTER TABLE `website_record`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Filtros para la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Filtros para la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `website_historiallona`
--
ALTER TABLE `website_historiallona`
  ADD CONSTRAINT `website_historiallona_creado_por_id_41888784_fk_auth_user_id` FOREIGN KEY (`creado_por_id`) REFERENCES `auth_user` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
