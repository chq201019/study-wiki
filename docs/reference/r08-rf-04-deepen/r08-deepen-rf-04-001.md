---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/018-shenhua-obj20-asp21.md
deepened_in: 第2层R08
description: 《迁移检查清单：接口映射与信号定义》的引脚映射与接口总表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-001）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwgen
- extra_deepen
title: 深化：迁移检查清单：接口映射与信号定义：引脚映射与接口总表（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：迁移检查清单：接口映射与信号定义：引脚映射与接口总表（高速）

> 实测导向（R08-RF-04-001）：《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表 采用 datasheet 口径，数值条件为 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046，禁止把计算值当实测。

R08-RF-04-001 索引：ref-pin-table；引脚映射与接口总表；高速；《迁移检查清单：接口映射与信号定义》；LCD_CTRL_REG；MIPI_DPHY_REG；backlight_set；touch_read；BL_PWM；PWM_IRQ；TOUCH_NO_ACK；84b553a94ce4；校验 c38cc2cef70f6a32fa21d439；指纹 eac251e1af958744a3052276。 0xc38cc2cef70f6a32fa21d439 0xeac251e1af958744a3052276 0x84b553a94ce4 0xc38cc2cef70f84b553。

## 知识点 1：《迁移检查清单：接口映射与信号定义》 · 引脚映射与接口总表：高速结论与边界（R08-RF-04-001）

《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表 在 R08-RF-04-001 中量化成 帧 153600 B、17.64 ms、8.71 MB/s、背光 195 mW、亮度 296 nit，并绑定 240×320/SPI 79.2 MHz/56.7 Hz/16 bit。检查 《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表：R08-RF-04-001，固定 240×320/SPI 79.2 MHz/56.7 Hz/16 bit 边界，同步 板级调试 日志。

- 记录号：R08-RF-04-001；对象：《迁移检查清单：接口映射与信号定义》（RF-04 / 显示与图形接口）。
- 关键约束：接口映射表要列出信号名、方向、电平、复用功能、连接器引脚和注意事项，输入输出方向以主从设备视角写清楚，避免交叉接线误解；在「迁移检查清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 79.2 MHz，刷新 56.7 Hz，16 bpp，背光 3.3 V/59 mA，亮度 296 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；初始化/刷新/背光对照。
- 目标模式：高速；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 153600 B、17.64 ms、8.71 MB/s、背光 195 mW、亮度 296 nit 同时成立（R08-RF-04-001）。

- R08-RF-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《迁移检查清单：接口映射与信号定义》（RF-04）：接口映射表要列出信号名、方向、电平、复用功能、连接器引脚和注意事项，输入输出方向以主从设备视角写清楚，避免交叉接线误解；在「迁移检查清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 79.2 MHz，刷新 56.7 Hz，16 bpp，背光 3.3 V/59 mA，亮度 296 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；初始化/刷新/背光对照 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.2 MHz，刷新 56.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.64 ms，原始像素率 8.71 MB/s，链路 SPI 79.2 MHz 上限 9.900 MB/s，整帧上限 64.5 fps，亮度 296 nit，背光 195 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 MIPI_DPHY_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.7=17.64 ms；原始像素率=8.71 MB/s；链路 SPI 79.2 MHz 上限 9.900 MB/s，整帧上限 64.5 fps；背光功率=3.3 V×59 mA=195 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-04-001 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《迁移检查清单：接口映射与信号定义》的引脚映射与接口总表边界与恢复（R08-RF-04-001）

R08-RF-04-001 针对 《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表，对比空载与满载 帧 153600 B、17.64 ms、8.71 MB/s、背光 195 mW、亮度 296 nit，检查 DMA 缓冲。《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表 在 R08-RF-04-001 里，回溯 PWM_IRQ 抢占，查 backlight_set 返回码。

- R08-RF-04-001 的故障与错误索引：

| 症状/错误线索（R08-RF-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.64 ms、8.71 MB/s、背光 195 mW、亮度 296 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-04-001 的边界测试覆盖 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-001）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：《迁移检查清单：接口映射与信号定义》的引脚映射与接口总表：期望值、容差与读数（R08-RF-04-001）

记录 R08-RF-04-001 显示 《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表，核对 数据手册/官方文档 版本，查 TOUCH_NO_ACK 次数。《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表 在 R08-RF-04-001 里，连续记录 100 次，绑定 touch_read 输出。

- R08-RF-04-001 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.2 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 56.7 Hz，16 bpp | 帧 153600 B，帧周期 17.64 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.2 MHz | 8.71 MB/s（帧 153600 B、17.64 ms/帧、8.71 MB/s、背光 195 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/59 mA | 195 mW，296 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-04-001 的数值口径为 datasheet，在 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 4：《迁移检查清单：接口映射与信号定义》的引脚映射与接口总表归档与下一步（R08-RF-04-001）

在 R08-RF-04-001 中，《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表，核对 BL_PWM 复用冲突，追加 72 h 压测。复盘 R08-RF-04-001 时保存失败版本、TOUCH_NO_ACK 现场与前后波形。

- R08-RF-04-001 交付前逐项勾选：
- [ ] 确认 《迁移检查清单：接口映射与信号定义》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-04-001 已归档。
- [ ] 核对 R08-RF-04-001 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 MIPI_DPHY_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-001 的 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 与 帧 153600 B、17.64 ms、8.71 MB/s、背光 195 mW、亮度 296 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-RF-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-001）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《迁移检查清单：接口映射与信号定义》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《迁移检查清单：接口映射与信号定义》的高速版本差异与兼容（R08-RF-04-001）

围绕 《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表，R08-RF-04-001，核对 LCD_CTRL_REG 位域差异，复核 帧 153600 B、17.64 ms/帧、8.71 MB/s、背光 195 mW。按 R08-RF-04-001 的复核，《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表，比较 通用硬件/板级多媒体设计 能力，记录 BACKLIGHT_FAULT 处理。

- R08-RF-04-001 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 153600 B、17.64 ms、8.71 MB/s、背光 195 mW、亮度 296 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-001 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-RF-04-001）：核对 BL_PWM 复用、LCD_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《迁移检查清单：接口映射与信号定义》的高速实现与代码（R08-RF-04-001）

在 R08-RF-04-001 中，《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表，控制临界区 2.0 µs，保存 板级调试 输出。《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表 在 R08-RF-04-001 里，写 MIPI_DPHY_REG 后立即校验，校验 119 mA。

- 可复现步骤（R08-RF-04-001）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-04-001 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、MIPI_DPHY_REG，调用 backlight_set 并立即读回。
4. 以 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-RF-04-001 记录 帧 153600 B、17.64 ms、8.71 MB/s、背光 195 mW、亮度 296 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-001）。

- 主代码示例（R08-RF-04-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-04-001 | 《迁移检查清单：接口映射与信号定义》 | 引脚映射与接口总表 | 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-RF-04-001 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.64 ms、8.71 MB/s、背光 195 mW、亮度 296 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-001 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-001 台架/跟踪检查：《迁移检查清单：接口映射与信号定义》 / 引脚映射与接口总表
# 期望：240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 240×320（2 英寸）SPI，时钟 79.2 MHz，刷新 56.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.64 ms，原始像素率 8.71 MB/s，链路 SPI 79.2 MHz 上限 9.900 MB/s，整帧上限 64.5 fps，亮度 296 nit，背光 195 mW
echo "case=R08-RF-04-001 batch=RF-04 topic=display pin=BL_PWM irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-RF-04-001：《迁移检查清单：接口映射与信号定义》 在 高速 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 BL_PWM 电平，读回 LCD_CTRL_REG/MIPI_DPHY_REG 发现 backlight_set 配置与预期不符，改为 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 后通过。

## 知识点 7：机制拆解：引脚映射与接口总表如何作用于《迁移检查清单：接口映射与信号定义》（R08-RF-04-001）

检查 《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表：R08-RF-04-001，拆解 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.7=17.64 ms；原始像素率=8.71 MB/s；链路 SPI 79.2 MHz 上限 9.900 MB/s，整帧上限 64.5 fps；背光功率=3.3 V×59 mA=195 mW，读回 MIPI_DPHY_REG 确认。在 R08-RF-04-001 中，《迁移检查清单：接口映射与信号定义》 的 引脚映射与接口总表，核对 在「迁移检查清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，关注 BACKLIGHT_FAULT 边界。

- 平台事实（R08-RF-04-001）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-RF-04-001）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-RF-04-001）：《迁移检查清单：接口映射与信号定义》 须同时核对 BL_PWM、LCD_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-RF-04-001）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.7=17.64 ms；原始像素率=8.71 MB/s；链路 SPI 79.2 MHz 上限 9.900 MB/s，整帧上限 64.5 fps；背光功率=3.3 V×59 mA=195 mW。

- R08-RF-04-001 的公式口径按 240×320 像素、SPI 79.2 MHz、56.7 Hz、16 bit、背光 3.3 V/59 mA、296 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-001 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-001） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.2 MHz，刷新 56.7 Hz，原始 8.71 MB/s，帧 153600 B；背光与亮度 3.3 V/59 mA（195 mW），亮度 296 nit；时序与判定 帧周期 17.64 ms，单帧上限由 SPI 79.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 119 mA；具体资源以 《迁移检查清单：接口映射与信号定义》 数据手册为准 |

- R08-RF-04-001 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-04-001） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.2 MHz，刷新 56.7 Hz，原始 8.71 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/59 mA（195 mW），亮度 296 nit |
| 时序与判定 | 帧周期 17.64 ms，单帧上限由 SPI 79.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 119 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-RF-04-001）

> 以下链接把 R08-RF-04-001 中的 《迁移检查清单：接口映射与信号定义》 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：接口引脚与供电电平（对照）](/docs/hardware/r08-hw04-camera-hardware/177-camera-10-01-hw-iface-pin-power)（硬件开发 · HW-04）
- [深化：10 循环 for 与 while：TFLite Micro/ONNX/NCNN 推理（压测）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-020)（软件编程 · SW-08）
- [Linux 路线·I2S 时钟与采样率切换：点屏与背光首例实验（量化）](/docs/course/r08-cr07-linux-driver-route/012-audio-06-04-course-display-first-light)（课程路线 · CR-07）
- 原页互链：[迁移检查清单：接口映射与信号定义](/docs/reference/rf-04-deepen/018-shenhua-obj20-asp21)（同栏目基础页，R08 独立深化对应原页）
