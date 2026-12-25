---
title: "ESP32-CAM（AI-Thinker 摄像头模组） 引脚映射"
sidebar_label: "ESP32-CAM（AI-Thinker 摄像头模组）"
description: "ESP32-CAM（AI-Thinker 摄像头模组） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# ESP32-CAM（AI-Thinker 摄像头模组） 引脚映射

> 本页是「ESP32-CAM（AI-Thinker 摄像头模组）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/esp/esp32-cam.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

这一节是本页最有价值的一张表。ESP32-CAM 的脚被摄像头、SD 卡、串口、PSRAM 分掉之后，能自由用的很少，接线前先把这张表读完。

### 排针完整对照表（AI-Thinker 原版）

| 排针丝印 | GPIO | 板上用途 | 能否自由用 | 备注 |
| --- | --- | --- | --- | --- |
| 5V | 电源 | 5 V 供电输入 | 电源脚 | 推荐供电入口，见第六节接线 |
| 3V3 | 电源 | 板上 LDO 稳压输出 | **不可反灌** | 不要从 3V3 脚给整块板供电，电流能力不足 |
| GND | 地 | 公共地 | — | 多个 GND 任选其一，接线必须共地 |
| U0T | GPIO1 | UART0 TX | 受限 | 烧录与日志占用；串口不用时可作普通 IO，但会丢日志 |
| U0R | GPIO3 | UART0 RX | 受限 | 同上 |
| IO0 | GPIO0 | 摄像头 XCLK + 下载 strapping 脚 | **否** | 下载时接 GND；运行时保持悬空或上拉，见第六节 |
| IO4 | GPIO4 | 闪光灯 LED + SD D1 | 受限 | 高电平点亮闪光灯；SD 4-bit 模式下与 D1 冲突 |
| IO2 | GPIO2 | SD D0 | 不用 SD 时可用 | strapping 脚，启动瞬间电平有要求 |
| IO14 | GPIO14 | SD CLK | 不用 SD 时可用 | strapping 脚 |
| IO15 | GPIO15 | SD CMD | 不用 SD 时可用 | strapping 脚 |
| IO13 | GPIO13 | SD D3 | 不用 SD 时可用 | 摄像头启用、不插卡时最稳的通用脚之一 |
| IO12 | GPIO12 | SD D2 | 不用 SD 时可用 | strapping 脚，与 Flash 电压采样有关 |
| IO16 | GPIO16 | 板载 PSRAM 片选 | **否** | PSRAM 的 /CE 走 GPIO16、SCLK 走 GPIO17（本板没引出 GPIO17），接外设会打乱 PSRAM |

### 摄像头占用引脚（DVP 并口，硬绑定）

| 摄像头信号 | GPIO | 说明 |
| --- | --- | --- |
| D0（Y2） | GPIO5 | 数据位 0 |
| D1（Y3） | GPIO18 | 数据位 1 |
| D2（Y4） | GPIO19 | 数据位 2 |
| D3（Y5） | GPIO21 | 数据位 3 |
| D4（Y6） | GPIO36 | 仅输入脚 |
| D5（Y7） | GPIO39 | 仅输入脚 |
| D6（Y8） | GPIO34 | 仅输入脚 |
| D7（Y9） | GPIO35 | 仅输入脚 |
| PCLK | GPIO22 | 像素时钟，由摄像头输出 |
| VSYNC | GPIO25 | 场同步 |
| HREF | GPIO23 | 行有效 |
| XCLK | GPIO0 | 主控给摄像头的主时钟，兼 strapping 脚 |
| SIOD（SDA） | GPIO26 | SCCB 配置总线，类 I2C |
| SIOC（SCL） | GPIO27 | SCCB 时钟 |
| PWDN | GPIO32 | 掉电控制，高电平掉电 |
| RESET | 未连接（代码里写 `-1`） | 模组硬件复位没引出来，走软件复位 |

这 15 根信号脚里，GPIO5 / 18 / 19 / 21 / 22 / 25 / 23 / 26 / 27 / 32 都没有引到排针上，你在排针表上看不到它们；GPIO34 / 35 / 36 / 39 是经典 ESP32 的仅输入脚，已经被数据总线占死。改引脚必须同步改 `camera_config_t`，但这张表是原厂硬件连线，**自己飞线改脚没有实际意义**。

### microSD 卡槽占用引脚（SDMMC Slot 1）

| SD 信号 | GPIO | 备注 |
| --- | --- | --- |
| CLK | GPIO14 | SD 时钟 |
| CMD | GPIO15 | 命令线 |
| D0 | GPIO2 | 1-bit 模式只用这根数据线 |
| D1 | GPIO4 | **兼闪光灯 LED**，复用冲突点 |
| D2 | GPIO12 | 4-bit 模式使用 |
| D3 | GPIO13 | 4-bit 模式使用 |

### 绝对不能碰的脚

| 引脚 | 原因 | 后果 |
| --- | --- | --- |
| **GPIO6 ～ GPIO11** | 模组内部 SPI Flash 的 CLK / MISO / MOSI / HD / WP / CS | 接外设打乱总线，芯片从 Flash 取指失败，**根本不启动，串口一片死寂**；CAM 板上这排脚没引出，也别飞线 |
| **GPIO16** | 板载 PSRAM 片选（WROVER 型模组内部连线） | 接外设会打乱 PSRAM 访问，摄像头缓冲崩溃 |
| **GPIO34 ～ GPIO39** | 仅输入脚，没有输出驱动器，没有内部上下拉 | 已被摄像头数据占用；空闲时也接不了 LED，悬空输入读数是乱码 |
| **GPIO0** | strapping 脚 + 摄像头 XCLK | 启动瞬间电平决定下载 / 运行模式，外设在这个脚上会导致误进下载模式 |
| **GPIO12** | strapping 脚，启动时采样决定 Flash 电压 | 外设把电平拉错可能导致 Flash 工作电压异常 |

经典 ESP32 的 strapping 脚还有 GPIO2、GPIO5、GPIO15，启动瞬间电平都有要求；其中 GPIO5 已被摄像头 D0 占用，GPIO2 / 15 在排针上，接外设时注意不要在复位瞬间把它们拉到错误电平。经典款完整引脚掩码与仅输入脚说明见 [ESP32（经典）](../../../hardware/boards/esp/esp32-classic) 第五节。

### 供电脚怎么选

| 入口 | 能不能供电 | 说明 |
| --- | --- | --- |
| 5V 排针 | **推荐** | 板上 LDO 从 5V 降到 3.3 V，峰值电流余量最大 |
| 3V3 排针 | 不推荐当输入 | 这是 LDO 的输出脚，反灌供电超过 LDO 能力，摄像头和 WiFi 峰值时必然掉压 |
| USB-TTL 的 3V3 | 只够下载调试 | 跑摄像头 + WiFi 时电流不够，容易复位 |

完整板卡介绍、开箱验证与排错见：[ESP32-CAM（AI-Thinker 摄像头模组） 开发板页](../../../hardware/boards/esp/esp32-cam.mdx)。
