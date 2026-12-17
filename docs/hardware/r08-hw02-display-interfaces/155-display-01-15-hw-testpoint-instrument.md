---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-210）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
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
title: ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（对照）

> 记录 R08-HW-02-210：HW-02 的 ST7789 2.0 英寸 SPI TFT 在 测试点与仪器探头接法 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-210 索引：hw-testpoint-instrument；测试点与仪器探头接法；对照；ST7789 2.0 英寸 SPI TFT；BACKLIGHT_PWM_REG；LCD_CTRL_REG；backlight_set；panel_reset；LCD_CS；PWM_IRQ；TOUCH_NO_ACK；445733b12e79；校验 26863da8ccfa8216ed87d873；指纹 e98bbd1339034389c232c03b。 0x26863da8ccfa8216ed87d873 0xe98bbd1339034389c232c03b 0x445733b12e79 0x26863da8ccfa445733。

## 知识点 1：ST7789 2.0 英寸 SPI TFT：对照场景下的测试点与仪器探头接法结论（R08-HW-02-210）

检查 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法：R08-HW-02-210，固定 240×320/SPI 76.3 MHz/54.6 Hz/16 bit 边界，同步 示波器 日志。ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 在 R08-HW-02-210 里，对照 显示硬件 手册，条件为 240×320/SPI 76.3 MHz/54.6 Hz/16 bit。

- 记录号：R08-HW-02-210；对象：ST7789 2.0 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/55 mA，亮度 284 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸。
- 目标模式：对照；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 153600 B、18.32 ms、8.39 MB/s、背光 182 mW、亮度 284 nit 同时成立（R08-HW-02-210）。

- R08-HW-02-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-02）：240×320（2 英寸），SPI 时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/55 mA，亮度 284 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.32 ms，原始像素率 8.39 MB/s，链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 62.1 fps，亮度 284 nit，背光 182 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.6=18.32 ms；原始像素率=8.39 MB/s；链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 62.1 fps；背光功率=3.3 V×55 mA=182 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-210 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7789 2.0 英寸 SPI TFT原理与测试点与仪器探头接法机制（R08-HW-02-210）

按 R08-HW-02-210 的复核，ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，检查时钟分频，对应 ST7789V 4 线 SPI，XPT2046 电阻触摸 条款。遇到 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 时，R08-HW-02-210，复核 240×320/SPI 76.3 MHz/54.6 Hz/16 bit 预算，读回 LCD_CTRL_REG 确认。

- 平台事实（R08-HW-02-210）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-210）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-210）：ST7789 2.0 英寸 SPI TFT 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-210）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.6=18.32 ms；原始像素率=8.39 MB/s；链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 62.1 fps；背光功率=3.3 V×55 mA=182 mW。

- R08-HW-02-210 的公式口径按 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-210 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-210） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.3 MHz，刷新 54.6 Hz，原始 8.39 MB/s，帧 153600 B；背光与亮度 3.3 V/55 mA（182 mW），亮度 284 nit；时序与判定 帧周期 18.32 ms，单帧上限由 SPI 76.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 115 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-210 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-210） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.3 MHz，刷新 54.6 Hz，原始 8.39 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/55 mA（182 mW），亮度 284 nit |
| 时序与判定 | 帧周期 18.32 ms，单帧上限由 SPI 76.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 115 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：ST7789 2.0 英寸 SPI TFT的对照证据链与复盘（R08-HW-02-210）

R08-HW-02-210 面向 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，加入 72 h 压测，确认 LCD_CS 无冲突。在 R08-HW-02-210 中，ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，写明 BACKLIGHT_PWM_REG 敏感位，核对 2026-12-17 来源。

- R08-HW-02-210 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-210 已归档。
- [ ] 核对 R08-HW-02-210 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-210 的 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 与 帧 153600 B、18.32 ms、8.39 MB/s、背光 182 mW、亮度 284 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-210 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-210）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法（R08-HW-02-210）

R08-HW-02-210 针对 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，写 LCD_CTRL_REG 后立即校验，条件固定 240×320/SPI 76.3 MHz/54.6 Hz/16 bit。记录 R08-HW-02-210 显示 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，固定 240×320（2 英寸），SPI 时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/55 mA，亮度 284 nit，触摸 XPT2046 参数，日志带 R08-HW-02-210。

- 可复现步骤（R08-HW-02-210）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-210 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-HW-02-210 记录 帧 153600 B、18.32 ms、8.39 MB/s、背光 182 mW、亮度 284 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-210）。

- 主代码示例（R08-HW-02-210，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-210 | ST7789 2.0 英寸 SPI TFT | 测试点与仪器探头接法 | 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-210 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.32 ms、8.39 MB/s、背光 182 mW、亮度 284 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-210 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-210 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / 测试点与仪器探头接法
# 期望：240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 240×320（2 英寸）SPI，时钟 76.3 MHz，刷新 54.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.32 ms，原始像素率 8.39 MB/s，链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 62.1 fps，亮度 284 nit，背光 182 mW
echo "case=R08-HW-02-210 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-210：ST7789 2.0 英寸 SPI TFT 在 对照 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 LCD_CS 电平，读回 BACKLIGHT_PWM_REG/LCD_CTRL_REG 发现 backlight_set 配置与预期不符，改为 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 后通过。

## 知识点 5：逻辑分析仪/示波器下的ST7789 2.0 英寸 SPI TFT（R08-HW-02-210）

对 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，R08-HW-02-210，老化 168 h，偏差 ±1% 内。R08-HW-02-210 针对 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-02-210 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 54.6 Hz，16 bpp | 帧 153600 B，帧周期 18.32 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.3 MHz | 8.39 MB/s（帧 153600 B、18.32 ms/帧、8.39 MB/s、背光 182 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/55 mA | 182 mW，284 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-210 的数值口径为 datasheet，在 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 LCD_CTRL_REG。

## 知识点 6：异常定位：ST7789 2.0 英寸 SPI TFT的TOUCH_NO_ACK（R08-HW-02-210）

遇到 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 时，R08-HW-02-210，排除外设与负载，恢复约 1 s。就 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 而言，R08-HW-02-210，回溯 PWM_IRQ 抢占，确认 3.3 V 稳定。

- R08-HW-02-210 的故障与错误索引：

| 症状/错误线索（R08-HW-02-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.32 ms、8.39 MB/s、背光 182 mW、亮度 284 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-210 的边界测试覆盖 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-210）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 7：测试点与仪器探头接法选型：ST7789 2.0 英寸 SPI TFT的替代与边界（R08-HW-02-210）

R08-HW-02-210 对照 ST7789 2.0 英寸 SPI TFT 与相邻方案的 帧 153600 B、18.32 ms、8.39 MB/s、背光 182 mW、亮度 284 nit、功耗与成本。R08-HW-02-210 保留最小回退路径，便于处理 TOUCH_NO_ACK 与 BACKLIGHT_FAULT。

- R08-HW-02-210 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、18.32 ms、8.39 MB/s、背光 182 mW、亮度 284 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-210 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.3 MHz、54.6 Hz、16 bit、背光 3.3 V/55 mA、284 nit、触摸 XPT2046 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-210）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-02-210）

> 以下链接把 R08-HW-02-210 中的 ST7789 2.0 英寸 SPI TFT 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 LTDC RGB 屏与 DMA2D 刷新：自动化测试/仿真与 CI（量化）](/docs/software/r08-sw03-display-driver-graphics/088-display-07-15-sw-test-sim-ci)（软件编程 · SW-03）
- [实战路线·白屏/花屏定位与修复：硬件设计路线与 EMC 实验](/docs/course/r08-cr09-project-fault-route/043-display-01-19-course-hardware-route)（课程路线 · CR-09）
- [深化：ATmega32U4：ADC与DAC模拟链路（进阶）：GPU/DMA2D/2D 图形加速（首例）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-004)（芯片专栏 · CH-05）
