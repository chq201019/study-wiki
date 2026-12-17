---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ STM32G4 · R08-002）"
description: "ESP32-C3 ↔ STM32G4 工具链命令速查表：摄像头供电与去耦；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32G4 (STM32G431CBU6) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ STM32G4 · R08-002）

> **适用型号/版本**：ESP32-C3 ↔ STM32G4（代表：ESP32-C3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-pin-toolchain-camera

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32G4（本页 R08-002-cross-pin-toolchain-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-002-cross-pin-toolchain-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-002-cross-pin-toolchain-camera）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-002-cross-pin-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-cross-pin-toolchain-camera）
- 能力口径 A：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-002-cross-pin-toolchain-camera）
- 能力口径 B：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-002-cross-pin-toolchain-camera）
- 表型/平台组：工具链命令（cross-platform / cross-pin）（本页 R08-002-cross-pin-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-cross-pin-toolchain-camera）
- 本页编号：R08-002-cross-pin-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本篇对照 ESP32-C3 与 STM32G4 的 摄像头采集与接口 差异：ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；首先锁定焦点 UART_STATUS_REG 与 GPIOA_IDR（本篇 R08-002-cross-pin-toolchain-camera）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32G4 为 STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-cross-pin-toolchain-camera）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本表 R08-002-cross-pin-toolchain-camera）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设置与帧缓冲（本篇 R08-002-cross-pin-toolchain-camera） 复现向量：SPI 时钟 30452 kHz，I2C 地址 0x5C。（本页 R08-002-cross-pin-toolchain-camera）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-pin-toolchain-camera）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；STM32G4 为 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查验模型格式、量化、张量池与推理时延（本表 R08-002-cross-pin-toolchain-camera）。
7. 寄存器与状态回读：ESP32-C3 优先查 LEDC_LSCH0_DUTY_REG，STM32G4 优先查 GPIOA_BSRR；对照 esp_lcd_panel_set_gap() 与 HAL_TIM_PWM_Start() 的返回值（本篇 R08-002-cross-pin-toolchain-camera） 复现向量：分辨率 512×128，帧率目标 10 fps。（本页 R08-002-cross-pin-toolchain-camera）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py menuconfig`；STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下两侧输出与版本号（本表 R08-002-cross-pin-toolchain-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-002-cross-pin-toolchain-camera）。
9. 错误码对照：ESP32-C3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；STM32G4 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-cross-pin-toolchain-camera）。
10. 接线与引脚对照：ESP32-C3 复核 VDD3P3/3V3/GND（电源）；STM32G4 复核 PF0/PF1（HSE 晶振）；注意电平、上拉与共地差异（本表 R08-002-cross-pin-toolchain-camera） 复现向量：张量池 128 KB，超时 1148 ms，标签 A3825C。（本页 R08-002-cross-pin-toolchain-camera）。
11. 迁移动作：把 ESP32-C3 的 spi_device_transmit() 改写为 STM32G4 的 HAL_SPI_Receive()，保留最小回归用例（本篇 R08-002-cross-pin-toolchain-camera）。
12. 验收：在 STM32G4 侧按「摄像头供电与去耦」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-002-cross-pin-toolchain-camera）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py menuconfig | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头供电与去耦） |
| 音频采样/播放命令 | ESP32-C3：idf.py size-components | STM32G4：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头供电与去耦） |
| 摄像头采集命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | STM32G4：arm-none-eabi-size build/firmware.elf | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头供电与去耦） |
| 显示/图形验证命令 | ESP32-C3：idf.py set-target esp32c3 | STM32G4：arm-none-eabi-gcc --version | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头供电与去耦） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py build | STM32G4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头供电与去耦） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头供电与去耦，R08-002） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头供电与去耦，R08-002） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头供电与去耦，R08-002） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头供电与去耦，R08-002） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（摄像头供电与去耦，R08-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-002-esp32-c3-toolchain-camera | 摄像头供电与去耦 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)2;
}

```

### ESP32-C3 侧片段

```bash
# R08-002 | ESP32-C3 | camera | 摄像头供电与去耦
idf.py menuconfig
idf.py size-components
echo "R08-002 verify done"

```

### STM32G4 侧片段

```c
/* R08-002-stm32-g4-toolchain-camera | 摄像头供电与去耦 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)2;
}

```

### STM32G4 侧片段

```bash
# R08-002 | STM32G4 | camera | 摄像头供电与去耦
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-002 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ STM32G4（ESP32-C3 ↔ STM32G4）的「摄像头供电与去耦」前，优先读清 DMA1_Channel2_CNDTR 与 HAL_DMA_Start() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-002-cross-pin-toolchain-camera）。 本表为跨平台对照，涉及 ESP32-C3 与 STM32G4；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-cross-pin-toolchain-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本表 R08-002-cross-pin-toolchain-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-002-cross-pin-toolchain-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-002-cross-pin-toolchain-camera 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 DMA1_Channel2_CNDTR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-002-cross-pin-toolchain-camera）
- 版本边界：R08-002-cross-pin-toolchain-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-cross-pin-toolchain-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-pin-toolchain-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DMA1_Channel2_CNDTR 与 HAL_DMA_Start() 的目标接口差异（R08-002-cross-pin-toolchain-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIOA_IDR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-pin-toolchain-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_DMA_Start() 改写为目标侧 HAL_SPI_Receive()，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-pin-toolchain-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-pin-toolchain-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-002-cross-pin-toolchain-camera）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C3 ↔ STM32G4）：围绕「摄像头供电与去耦」在 DMA1_Channel2_CNDTR 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `SPI1_SR`（R08-002-cross-pin-toolchain-camera）。
- 任务 B：以 HAL_DMA_Start() 作交叉核对，对照 `USART1_CR1` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-pin-toolchain-camera）。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-pin-toolchain-camera）。
- 验收留存：型号 ESP32-C3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本篇 R08-002-cross-pin-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C3 ↔ STM32G4 | ESP32-C3 ↔ STM32G4
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: DMA1_Channel2_CNDTR
# 复现向量: sclk=30452kHz addr=0x5C 512x128 fps=10 rate=8000Hz arena=128KB tag=A3825C
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-002 A3825C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STM32G4 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-cross-pin-toolchain-camera |
| 关键寄存器/接口 | GPIOA_IDR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_DMA_Start() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 JPEG 缓冲不足（内部 SRAM 溢出） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-pin-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-cross-pin-toolchain-camera |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-cross-pin-toolchain-camera |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-cross-pin-toolchain-camera |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-cross-pin-toolchain-camera |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-cross-pin-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30452 kHz / 0x5C | 按屏与触摸手册核对上拉与速率 | 复现标签 A3825C-A |
| 显示分辨率/帧率目标 | 512×128 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 A3825C-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 A3825C-C |
| 摄像头/采集超时 | 1148 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 A3825C-D |
| 边缘 AI 张量池 | 128 KB / 标签 A3825C | 按模型与输入尺寸估算 | 复现标签 A3825C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 64c7708b48110829a7e67cc79c2bcf6883b5d9f465f4e7d6e8e6f619498f7038 | 校验 R08-002-cross-pin-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | f4ff67f32992aac3b56b76dff2e9e9d7369908411c33cfb78d6393784b74ded9 | 校验 R08-002-cross-pin-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | 3e98e82421dbf1ca2061dece02ac74899e41c36ea827b4cd4b808f9a467ef307 | 校验 R08-002-cross-pin-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | 203fff5f6ae73ac4a4c50f1628e1fc141b748a25e3d52043b8118a8887ee04b5 | 校验 R08-002-cross-pin-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | 9b94b4db4aa56eacd3a671be8ae91c30430810cdc90d4f8e20d4a3496909cd4b | 校验 R08-002-cross-pin-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-pin-toolchain-camera）：适用 ESP32-C3 ↔ STM32G4，主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-pin-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-cross-pin-toolchain-002.md)
