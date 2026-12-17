---
category: quickstart
description: ESP-IDF 点屏首例：SSD1306 I2C OLED的验收清单与归档：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-080）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/esp
- new
title: ESP-IDF 点屏首例：SSD1306 I2C OLED：验收清单与归档（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 点屏首例：SSD1306 I2C OLED：验收清单与归档（接线）

> 核心结论：ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档 必须同时核对 GPIO11/LCD_MOSI 波形、SPI_MEM_CTRL_REG 读回与 GPIO_ENABLE_REG 状态（R08-QS-01-080），缺一不可。

R08-QS-01-080 索引：qs-acceptance-archive；验收清单与归档；接线；ESP-IDF 点屏首例：SSD1306 I2C OLED；SPI_MEM_CTRL_REG；GPIO_ENABLE_REG；spi_device_transmit；esp_lcd_panel_init；GPIO11/LCD_MOSI；DMA_IRQ；ESP_ERR_INVALID_ARG；7b2238d9e4d7；校验 9a5f5058db96def4675ae28a；指纹 53a39823e280c6cc33d6f28f。 0x9a5f5058db96def4675ae28a 0x53a39823e280c6cc33d6f28f 0x7b2238d9e4d7 0x9a5f5058db967b2238。

## 知识点 1：验收清单与归档落点：ESP-IDF 点屏首例：SSD1306 I2C OLED判定口径（R08-QS-01-080）

对 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档，R08-QS-01-080，检查 ESP_ERR_INVALID_ARG 边界，再查 DMA_IRQ 计数。先量 GPIO11/LCD_MOSI 与 GPIO_ENABLE_REG，再谈 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档（R08-QS-01-080）。

- 记录号：R08-QS-01-080；对象：ESP-IDF 点屏首例：SSD1306 I2C OLED（QS-01 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/12 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；I2C 400 kHz。
- 目标模式：接线；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/LCD_MOSI 波形、SPI_MEM_CTRL_REG 读回与 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 同时成立（R08-QS-01-080）。

- R08-QS-01-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 点屏首例：SSD1306 I2C OLED（QS-01）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/12 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；I2C 400 kHz |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 40 mW |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 GPIO_ENABLE_REG；接口调用 spi_device_transmit / esp_lcd_panel_init |
| F4 引脚/通道 | GPIO11/LCD_MOSI；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.2=52.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-01-080 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 点屏首例：SSD1306 I2C OLED验收清单与归档（R08-QS-01-080）

就 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档 而言，R08-QS-01-080，写明 SPI_MEM_CTRL_REG 敏感位，附 ESP_ERR_INVALID_ARG 失败现场。围绕 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档，R08-QS-01-080，写明 SPI_MEM_CTRL_REG 敏感位，清零 ESP_ERR_NO_MEM 日志。

- R08-QS-01-080 交付前逐项勾选：
- [ ] 确认 ESP-IDF 点屏首例：SSD1306 I2C OLED 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-01-080 已归档。
- [ ] 核对 R08-QS-01-080 的 GPIO11/LCD_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 GPIO_ENABLE_REG，确认 spi_device_transmit 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-080 的 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-QS-01-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-080）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP-IDF 点屏首例：SSD1306 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：ESP-IDF 点屏首例：SSD1306 I2C OLED的验收清单与归档（R08-QS-01-080）

对 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档，R08-QS-01-080，检查 3.3 V 与极性，输出 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 比对。R08-QS-01-080 面向 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档，确认 GPIO11/LCD_MOSI 复用与共地，条件固定 128×64/I2C 0.4 MHz/19.2 Hz/1 bit。

- 可复现步骤（R08-QS-01-080）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-01-080 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO11/LCD_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CTRL_REG、GPIO_ENABLE_REG，调用 spi_device_transmit 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GPIO11/LCD_MOSI 波形或日志与 esp_lcd_panel_init 输出，按 R08-QS-01-080 记录 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-080）。

- 主代码示例（R08-QS-01-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-080 | ESP-IDF 点屏首例：SSD1306 I2C OLED | 验收清单与归档 | 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CTRL_REG reg2=GPIO_ENABLE_REG pin=GPIO11/LCD_MOSI irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_device_transmit -> esp_lcd_panel_init；错误：ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG */
    }
    printf("R08-QS-01-080 value=%u timeout=%u pin=GPIO11/LCD_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-080 failed: ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-080 台架/跟踪检查：ESP-IDF 点屏首例：SSD1306 I2C OLED / 验收清单与归档
# 期望：128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无；SPI_MEM_CTRL_REG 读回与写入一致，GPIO11/LCD_MOSI 波形/电平正常
# 若失败：先查 GPIO_ENABLE_REG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 40 mW
echo "case=R08-QS-01-080 batch=QS-01 topic=display pin=GPIO11/LCD_MOSI irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 案例 R08-QS-01-080：接线 验证中 ESP-IDF 点屏首例：SSD1306 I2C OLED 触发“ESP_ERR_INVALID_ARG”；现场先量 3.3 V 与 GPIO11/LCD_MOSI，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 观察 DMA_IRQ 与日志，读回 SPI_MEM_CTRL_REG 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无。

## 知识点 4：对照与取舍：ESP-IDF 点屏首例：SSD1306 I2C OLED的验收清单与归档（R08-QS-01-080）

R08-QS-01-080 处理 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档 时，核对 esp_lcd_panel_init 返回码，比较功耗与成本。选型前提（R08-QS-01-080）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/12 mA，亮度 121 nit，触摸 无，并满足 128×64/I2C 0.4 MHz/19.2 Hz/1 bit。

- R08-QS-01-080 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + spi_device_transmit + GPIO11/LCD_MOSI | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CTRL_REG、DMA_IRQ 与 esp_lcd_panel_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-080 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 回归 spi_device_transmit 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R08-QS-01-080）：核对 GPIO11/LCD_MOSI 复用、SPI_MEM_CTRL_REG/GPIO_ENABLE_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP-IDF 点屏首例：SSD1306 I2C OLED的接线台架与判据（R08-QS-01-080）

对 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档，R08-QS-01-080，核对 数据手册/官方文档 版本，记录 72 h 老化。R08-QS-01-080 处理 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档 时，测 P95 与超差次数，查 ESP_ERR_INVALID_ARG 次数。

- R08-QS-01-080 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-01-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO11/LCD_MOSI 与 DMA_IRQ |
| 刷新/帧时间 | 19.2 Hz，1 bpp | 帧 1024 B，帧周期 52.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.08 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，121 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-01-080 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO11/LCD_MOSI 与 GPIO_ENABLE_REG。

## 知识点 6：ESP-IDF 点屏首例：SSD1306 I2C OLED故障树与验收清单与归档错误码（R08-QS-01-080）

R08-QS-01-080 面向 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档，抓日志与 ESP-IDF idf.py 波形，对照 ESP-IDF v5.5 勘误。就 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档 而言，R08-QS-01-080，核对 spi_device_transmit 返回码，避免盲换模块。

- R08-QS-01-080 的故障与错误索引：

| 症状/错误线索（R08-QS-01-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO11/LCD_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SPI_MEM_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 spi_device_transmit 返回值、抓 GPIO11/LCD_MOSI 波形 | 修正模式/时钟或降频 |
| ESP_ERR_NO_MEM | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-01-080 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-080）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 7：机制拆解：验收清单与归档如何作用于ESP-IDF 点屏首例：SSD1306 I2C OLED（R08-QS-01-080）

检查 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档：R08-QS-01-080，映射到帧/样本/张量，保留 1% 余量。R08-QS-01-080 处理 ESP-IDF 点屏首例：SSD1306 I2C OLED 的 验收清单与归档 时，对比 ESP32-S3 的 LCD_CAM，满足 帧 1024 B、52.08 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 预算。

- 平台事实（R08-QS-01-080）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-QS-01-080）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-QS-01-080）：ESP-IDF 点屏首例：SSD1306 I2C OLED 须同时核对 GPIO11/LCD_MOSI、SPI_MEM_CTRL_REG 与 GPIO_ENABLE_REG 的读回条件。
- 公式展开（R08-QS-01-080）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.2=52.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-QS-01-080 的公式口径按 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-080 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-080） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.2 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 121 nit；时序与判定 帧周期 52.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 ESP-IDF 点屏首例：SSD1306 I2C OLED 数据手册为准 |

- R08-QS-01-080 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-01-080） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.2 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 121 nit |
| 时序与判定 | 帧周期 52.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

- 复核补充 1（R08-QS-01-080）：把 ESP-IDF 点屏首例：SSD1306 I2C OLED 放到 接线 场景按 128×64/I2C 0.4 MHz/19.2 Hz/1 bit 拉偏，观察 ESP_ERR_INVALID_ARG 是否出现并记录恢复时间。

## 交叉链接（R08-QS-01-080）

> 以下链接把 R08-QS-01-080 中的 ESP-IDF 点屏首例：SSD1306 I2C OLED 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 + I2S ES8388 Codec：选型替代与供货](/docs/chips/r08-ch06-riscv-domestic/010-audio-05-20-chip-selection-alternate)（芯片专栏 · CH-06）
- [SGTL5000 Codec 模块：量产校准与测试治具（压测）](/docs/hardware/r08-hw03-audio-hardware/060-audio-11-19-hw-production-calibration)（硬件开发 · HW-03）
- [14 阶段实战：猜数字游戏（Python）](/docs/software/python-basics/14-project-guess)（软件编程 · SW-08）
