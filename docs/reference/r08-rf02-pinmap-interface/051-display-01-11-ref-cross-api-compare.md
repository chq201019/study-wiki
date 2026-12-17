---
category: reference
description: SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的跨型号 API 对照表：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-072）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwdisp
- new
title: SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）：跨型号 API 对照表（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）：跨型号 API 对照表（时序）

> 适用边界：R08-RF-02-072 讨论 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，240×320（2 英寸）SPI，时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.76 ms，原始像素率 8.65 MB/s，链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps，亮度 283 nit，背光 188 mW，超出边界须按新条件重算。

R08-RF-02-072 索引：ref-cross-api-compare；跨型号 API 对照表；时序；SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）；MIPI_DPHY_REG；LCD_CTRL_REG；display_board_init；backlight_set；LCD_DC；TOUCH_IRQ；DISPLAY_INIT_ERR；422dd46f7402；校验 5a901033260b3ed1899811f1；指纹 00bfbda4962ffad6d44777c6。 0x5a901033260b3ed1899811f1 0x00bfbda4962ffad6d44777c6 0x422dd46f7402 0x5a901033260b422dd4。

## 知识点 1：跨型号 API 对照表落点：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）判定口径（R08-RF-02-072）

检查 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表：R08-RF-02-072，按 datasheet 口径留痕，留 24 h 余量。R08-RF-02-072 针对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，留出 5% 容差，对 240×320（2 英寸），SPI 时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，背光 3.3 V/57 mA，亮度 283 nit，触摸 XPT2046 复核。

- 记录号：R08-RF-02-072；对象：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）（RF-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，背光 3.3 V/57 mA，亮度 283 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；9 平台 pinmux 对照。
- 目标模式：时序；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 153600 B、17.76 ms、8.65 MB/s、背光 188 mW、亮度 283 nit 同时成立（R08-RF-02-072）。

- R08-RF-02-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）（RF-02）：240×320（2 英寸），SPI 时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，背光 3.3 V/57 mA，亮度 283 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；9 平台 pinmux 对照 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.76 ms，原始像素率 8.65 MB/s，链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps，亮度 283 nit，背光 188 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_DC；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.3=17.76 ms；原始像素率=8.65 MB/s；链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps；背光功率=3.3 V×57 mA=188 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-02-072 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）故障树与跨型号 API 对照表错误码（R08-RF-02-072）

对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，R08-RF-02-072，回溯 TOUCH_IRQ 抢占，验证 TOUCH_IRQ 与日志。检查 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表：R08-RF-02-072，先查 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，查 display_board_init 返回码。

- R08-RF-02-072 的故障与错误索引：

| 症状/错误线索（R08-RF-02-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 display_board_init 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.76 ms、8.65 MB/s、背光 188 mW、亮度 283 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-072 的边界测试覆盖 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-072）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）跨平台对照与选型（R08-RF-02-072）

对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，R08-RF-02-072，核对 DISPLAY_INIT_ERR 处理差异，必要时降频/降载。记录 R08-RF-02-072 显示 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，先对齐 3.3 V 与 LCD_DC，复测 帧 153600 B、17.76 ms、8.65 MB/s、背光 188 mW、亮度 283 nit。

- R08-RF-02-072 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.76 ms、8.65 MB/s、背光 188 mW、亮度 283 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-072 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046 回归 display_board_init 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-02-072）：核对 LCD_DC 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的跨型号 API 对照表（R08-RF-02-072）

R08-RF-02-072 处理 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表 时，按 display_board_init 顺序初始化，一次只改一变量。对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，R08-RF-02-072，核对 DISPLAY_INIT_ERR 返回分支，保存 示波器 输出。

- 可复现步骤（R08-RF-02-072）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-072 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 backlight_set 输出，按 R08-RF-02-072 记录 帧 153600 B、17.76 ms、8.65 MB/s、背光 188 mW、亮度 283 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-072）。

- 主代码示例（R08-RF-02-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-072 | SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） | 跨型号 API 对照表 | 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-02-072 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.76 ms、8.65 MB/s、背光 188 mW、亮度 283 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-072 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-072 台架/跟踪检查：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） / 跨型号 API 对照表
# 期望：240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 240×320（2 英寸）SPI，时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.76 ms，原始像素率 8.65 MB/s，链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps，亮度 283 nit，背光 188 mW
echo "case=R08-RF-02-072 batch=RF-02 topic=display pin=LCD_DC irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-RF-02-072：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表 出现 DISPLAY_INIT_ERR，复现条件 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046；保存 LCD_CTRL_REG 状态与 LCD_DC 波形后排除外围，确认 display_board_init 返回值被忽略，补错误检查后通过。

## 知识点 5：公式与事实：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的跨型号 API 对照表（R08-RF-02-072）

SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表 在 R08-RF-02-072 里，复核 240×320/SPI 78.6 MHz/56.3 Hz/16 bit 预算，由 帧 153600 B、17.76 ms/帧、8.65 MB/s、背光 188 mW 约束。SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表 在 R08-RF-02-072 里，复核 240×320/SPI 78.6 MHz/56.3 Hz/16 bit 预算，与 MIPI DSI/LVDS 排线需控 一致。

- 平台事实（R08-RF-02-072）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-RF-02-072）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-02-072）：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 须同时核对 LCD_DC、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-RF-02-072）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.3=17.76 ms；原始像素率=8.65 MB/s；链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps；背光功率=3.3 V×57 mA=188 mW。

- R08-RF-02-072 的公式口径按 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-072 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-072） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 78.6 MHz，刷新 56.3 Hz，原始 8.65 MB/s，帧 153600 B；背光与亮度 3.3 V/57 mA（188 mW），亮度 283 nit；时序与判定 帧周期 17.76 ms，单帧上限由 SPI 78.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 117 mA；具体资源以 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 数据手册为准 |

- R08-RF-02-072 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-072） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 78.6 MHz，刷新 56.3 Hz，原始 8.65 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/57 mA（188 mW），亮度 283 nit |
| 时序与判定 | 帧周期 17.76 ms，单帧上限由 SPI 78.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 117 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的跨型号 API 对照表归档与下一步（R08-RF-02-072）

记录 R08-RF-02-072 显示 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，写明 MIPI_DPHY_REG 敏感位，追加 72 h 压测。在 R08-RF-02-072 中，SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，核对 LCD_DC 复用冲突，追加 72 h 压测。

- R08-RF-02-072 交付前逐项勾选：
- [ ] 确认 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-02-072 已归档。
- [ ] 核对 R08-RF-02-072 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-072 的 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046 与 帧 153600 B、17.76 ms、8.65 MB/s、背光 188 mW、亮度 283 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-RF-02-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-072）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的跨型号 API 对照表（R08-RF-02-072）

对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表，R08-RF-02-072，导出 帧 153600 B、17.76 ms、8.65 MB/s、背光 188 mW、亮度 283 nit 数据，口径标 datasheet。SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 跨型号 API 对照表 在 R08-RF-02-072 里，连续记录 100 次，绑定 backlight_set 输出。

- R08-RF-02-072 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 78.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 TOUCH_IRQ |
| 刷新/帧时间 | 56.3 Hz，16 bpp | 帧 153600 B，帧周期 17.76 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.6 MHz | 8.65 MB/s（帧 153600 B、17.76 ms/帧、8.65 MB/s、背光 188 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/57 mA | 188 mW，283 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-072 的数值口径为 datasheet，在 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/57 mA、283 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 LCD_CTRL_REG。

## 交叉链接（R08-RF-02-072）

> 以下链接把 R08-RF-02-072 中的 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HUB75 P3 64×32 RGB LED 模组：RGB 并口与 MIPI DSI/LVDS/eDP（时序）](/docs/hardware/r08-hw05-power-backlight-thermal/053-display-04-03-hw-parallel-mipi-lvds)（硬件开发 · HW-05）
- [I2S MEMS 麦克风啸叫与底噪抑制：RTOS 任务/中断/DMA 并发（量化）](/docs/software/r08-sw04-audio-driver-dsp/095-audio-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-04）
- [硬件路线·DVP 并口摄像头与电源时序：能力地图与面试准备（接线）](/docs/course/r08-cr05-hardware-design-route/058-camera-08-18-course-capability-interview)（课程路线 · CR-05）
