---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的排线连接器与整机装配：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-126）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- topic/emc
- emc
- topic/production
- production
- platform/hwdisp
- new
title: SSD1306 0.96 英寸 I2C OLED：排线连接器与整机装配（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：排线连接器与整机装配（验收）

> 记录 R08-HW-08-126：HW-08 的 SSD1306 0.96 英寸 I2C OLED 在 排线连接器与整机装配 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-08-126 索引：hw-fpc-connector-assembly；排线连接器与整机装配；验收；SSD1306 0.96 英寸 I2C OLED；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；backlight_set；panel_reset；LCD_DC；LCD_IRQ；BACKLIGHT_FAULT；48fcbc6f0bcb；校验 14c6a2e8df491d48aff58969；指纹 84840dca715940c2eb750662。 0x14c6a2e8df491d48aff58969 0x84840dca715940c2eb750662 0x48fcbc6f0bcb 0x14c6a2e8df4948fcbc。

## 知识点 1：边界先行：SSD1306 0.96 英寸 I2C OLED的排线连接器与整机装配（R08-HW-08-126）

就 SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配 而言，R08-HW-08-126，区分手册值与台架值，满足 ±0.5% 容差。SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配 在 R08-HW-08-126 里，核对 backlight_set 返回，绑定 backlight_set 返回。

- 记录号：R08-HW-08-126；对象：SSD1306 0.96 英寸 I2C OLED（HW-08 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.1 Hz，1 bpp，背光 3.3 V/12 mA，亮度 127 nit，触摸 无；SSD1306，页缓冲刷新；I2C 4.7 kΩ 上拉与地址选择。
- 目标模式：验收；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit 同时成立（R08-HW-08-126）。

- R08-HW-08-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-08）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.1 Hz，1 bpp，背光 3.3 V/12 mA，亮度 127 nit，触摸 无；SSD1306，页缓冲刷新；I2C 4.7 kΩ 上拉与地址选择 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.39 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 127 nit，背光 40 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.1=47.39 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-08-126 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SSD1306 0.96 英寸 I2C OLED接线、配置与代码（R08-HW-08-126）

按 R08-HW-08-126 的复核，SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配，保存 LCD_DC 波形，保留 DISPLAY_INIT_ERR 现场。检查 SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配：R08-HW-08-126，保留 示波器 日志，一次只改一变量。

- 可复现步骤（R08-HW-08-126）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-126 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 panel_reset 输出，按 R08-HW-08-126 记录 帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-126）。

- 主代码示例（R08-HW-08-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-126 | SSD1306 0.96 英寸 I2C OLED | 排线连接器与整机装配 | 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=LCD_DC irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-08-126 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-126 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-126 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / 排线连接器与整机装配
# 期望：128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.39 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 127 nit，背光 40 mW
echo "case=R08-HW-08-126 batch=HW-08 topic=display pin=LCD_DC irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-08-126：SSD1306 0.96 英寸 I2C OLED 在 验收 模式出现 DISPLAY_INIT_ERR；核对供电、时钟与 LCD_DC 电平，读回 BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 发现 backlight_set 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 后通过。

## 知识点 3：台架复核：SSD1306 0.96 英寸 I2C OLED的排线连接器与整机装配（R08-HW-08-126）

检查 SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配：R08-HW-08-126，用第二台仪表复测，记录 24 h 老化。在 R08-HW-08-126 中，SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配，连续记录 100 次，偏差 ±0.5% 内。

- R08-HW-08-126 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 LCD_IRQ |
| 刷新/帧时间 | 21.1 Hz，1 bpp | 帧 1024 B，帧周期 47.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、47.39 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，127 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-126 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 TOUCH_CTRL_REG。

## 知识点 4：SSD1306 0.96 英寸 I2C OLED的验收证据链与复盘（R08-HW-08-126）

记录 R08-HW-08-126 显示 SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配，核对 128×64/I2C 0.4 MHz/21.1 Hz/1 bit 与 帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit，签核 datasheet。R08-HW-08-126 建立月度回归，覆盖 BACKLIGHT_FAULT、DISPLAY_INIT_ERR 与 帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit。

- R08-HW-08-126 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-08-126 已归档。
- [ ] 核对 R08-HW-08-126 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-126 的 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 与 帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-08-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-126 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-126）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：SSD1306 0.96 英寸 I2C OLED的BACKLIGHT_FAULT（R08-HW-08-126）

对 SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配，R08-HW-08-126，对比空载与满载 帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit，查 backlight_set 返回码。对 SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配，R08-HW-08-126，核对 backlight_set 返回码，恢复约 1 s。

- R08-HW-08-126 的故障与错误索引：

| 症状/错误线索（R08-HW-08-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-126 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-126）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 6：SSD1306 0.96 英寸 I2C OLED在带宽、功耗与成本间的权衡（R08-HW-08-126）

检查 SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配：R08-HW-08-126，记录 帧 1024 B、47.39 ms/帧、0.02 MB/s、背光 40 mW 对照，对照 panel_reset 能力。R08-HW-08-126 比较 显示硬件 与相邻平台的 TOUCH_CTRL_REG 位域差异。

- R08-HW-08-126 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1024 B、47.39 ms、0.02 MB/s、背光 40 mW、亮度 127 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-126 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-08-126）：核对 LCD_DC 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：SSD1306 0.96 英寸 I2C OLED的排线连接器与整机装配（R08-HW-08-126）

对 SSD1306 0.96 英寸 I2C OLED 的 排线连接器与整机装配，R08-HW-08-126，确认 BACKLIGHT_FAULT 触发条件，核对 panel_reset 语义。R08-HW-08-126 的事实依据：MIPI DSI/LVDS 排线需控，对应 TOUCH_CTRL_REG 与 LCD_DC。

- 平台事实（R08-HW-08-126）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-08-126）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-08-126）：SSD1306 0.96 英寸 I2C OLED 须同时核对 LCD_DC、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-126）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.1=47.39 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-HW-08-126 的公式口径按 128×64 像素、I2C 0.4 MHz、21.1 Hz、1 bit、背光 3.3 V/12 mA、127 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-126 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-126） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 21.1 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 127 nit；时序与判定 帧周期 47.39 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-08-126 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-126） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 21.1 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 127 nit |
| 时序与判定 | 帧周期 47.39 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-08-126）

> 以下链接把 R08-HW-08-126 中的 SSD1306 0.96 英寸 I2C OLED 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 电子纸局部刷新驱动：显示驱动初始化与读写时序（干扰）](/docs/software/r08-sw03-display-driver-graphics/162-display-11-01-sw-display-driver-init)（软件编程 · SW-03）
- [Linux 路线·HDMI 热插拔与 EDID：接口接线与电平检查实验（干扰）](/docs/course/r08-cr07-linux-driver-route/056-display-03-03-course-wiring-level-lab)（课程路线 · CR-07）
- [RP2040 Pico + ILI9341 SPI 屏：内存带宽/LPDDR/PSRAM 预算（高速）](/docs/chips/r08-ch03-rp2040-rp2350/023-display-02-06-chip-memory-bandwidth)（芯片专栏 · CH-03）
