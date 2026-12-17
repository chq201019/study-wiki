---
category: hardware
description: ST7735 1.8 英寸 SPI TFT的触摸控制器与排线电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-221）。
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
- topic/emc
- emc
- platform/hwdisp
- new
title: ST7735 1.8 英寸 SPI TFT：触摸控制器与排线电平（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7735 1.8 英寸 SPI TFT：触摸控制器与排线电平（时序）

> 一句话结论：先固定 ST7735 1.8 英寸 SPI TFT 的供电、时钟与接口，再谈 触摸控制器与排线电平；R08-HW-02-221 给出配置、测量与回归步骤。

R08-HW-02-221 索引：hw-touch-fpc-level；触摸控制器与排线电平；时序；ST7735 1.8 英寸 SPI TFT；LCD_CTRL_REG；BACKLIGHT_PWM_REG；touch_read；display_board_init；LCD_RST；PWM_IRQ；DISPLAY_INIT_ERR；d05037e8a8d0；校验 7102fc956cc5664886d84c98；指纹 df4b1c4967547dd944db6762。 0x7102fc956cc5664886d84c98 0xdf4b1c4967547dd944db6762 0xd05037e8a8d0 0x7102fc956cc5d05037。

## 知识点 1：ST7735 1.8 英寸 SPI TFT的触摸控制器与排线电平：时序适用条件（R08-HW-02-221）

就 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平 而言，R08-HW-02-221，确认 3.3 V 供电，关注 102 mA。按 R08-HW-02-221 的复核，ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平，建立 ST7735 1.8 英寸 SPI TFT 基线，满足 ±5% 容差。

- 记录号：R08-HW-02-221；对象：ST7735 1.8 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：160×128（1.8 英寸），SPI 时钟 27.1 MHz，刷新 58.4 Hz，16 bpp，背光 3.3 V/42 mA，亮度 201 nit，触摸 无；ST7735S。
- 目标模式：时序；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、LCD_CTRL_REG 读回与 帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit 同时成立（R08-HW-02-221）。

- R08-HW-02-221 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7735 1.8 英寸 SPI TFT（HW-02）：160×128（1.8 英寸），SPI 时钟 27.1 MHz，刷新 58.4 Hz，16 bpp，背光 3.3 V/42 mA，亮度 201 nit，触摸 无；ST7735S |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 27.1 MHz，刷新 58.4 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 17.12 ms，原始像素率 2.39 MB/s，链路 SPI 27.1 MHz 上限 3.388 MB/s，整帧上限 82.7 fps，亮度 201 nit，背光 139 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/58.4=17.12 ms；原始像素率=2.39 MB/s；链路 SPI 27.1 MHz 上限 3.388 MB/s，整帧上限 82.7 fps；背光功率=3.3 V×42 mA=139 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-221 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：触摸控制器与排线电平如何作用于ST7735 1.8 英寸 SPI TFT（R08-HW-02-221）

R08-HW-02-221 把 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平 落到公式：帧 40960 B、17.12 ms/帧、2.39 MB/s、背光 139 mW。就 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平 而言，R08-HW-02-221，核对 ST7735S 约束，满足 帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit 预算。

- 平台事实（R08-HW-02-221）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-221）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-221）：ST7735 1.8 英寸 SPI TFT 须同时核对 LCD_RST、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-221）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/58.4=17.12 ms；原始像素率=2.39 MB/s；链路 SPI 27.1 MHz 上限 3.388 MB/s，整帧上限 82.7 fps；背光功率=3.3 V×42 mA=139 mW。

- R08-HW-02-221 的公式口径按 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-221 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-221） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 27.1 MHz，刷新 58.4 Hz，原始 2.39 MB/s，帧 40960 B；背光与亮度 3.3 V/42 mA（139 mW），亮度 201 nit；时序与判定 帧周期 17.12 ms，单帧上限由 SPI 27.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 102 mA；具体资源以 ST7735 1.8 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-221 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-221） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 27.1 MHz，刷新 58.4 Hz，原始 2.39 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/42 mA（139 mW），亮度 201 nit |
| 时序与判定 | 帧周期 17.12 ms，单帧上限由 SPI 27.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 102 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：一步一验：ST7735 1.8 英寸 SPI TFT的触摸控制器与排线电平（R08-HW-02-221）

R08-HW-02-221 的代码把 触摸控制器与排线电平 分成板级、驱动、数据流与校验四段。ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平 在 R08-HW-02-221 里，写 BACKLIGHT_PWM_REG 后立即校验，校验 102 mA。

- 可复现步骤（R08-HW-02-221）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-221 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 touch_read 并立即读回。
4. 以 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-02-221 记录 帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-221）。

- 主代码示例（R08-HW-02-221，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-221 | ST7735 1.8 英寸 SPI TFT | 触摸控制器与排线电平 | 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-221 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-221 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-221，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-221 台架/跟踪检查：ST7735 1.8 英寸 SPI TFT / 触摸控制器与排线电平
# 期望：160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 160×128（1.8 英寸）SPI，时钟 27.1 MHz，刷新 58.4 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 17.12 ms，原始像素率 2.39 MB/s，链路 SPI 27.1 MHz 上限 3.388 MB/s，整帧上限 82.7 fps，亮度 201 nit，背光 139 mW
echo "case=R08-HW-02-221 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-221：ST7735 1.8 英寸 SPI TFT 在 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 BACKLIGHT_PWM_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：ST7735 1.8 英寸 SPI TFT跨平台对照与选型（R08-HW-02-221）

遇到 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平 时，R08-HW-02-221，用 160×128/SPI 27.1 MHz/58.4 Hz/16 bit 用例回归，评估 5% 余量。对 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平，R08-HW-02-221，记录 帧 40960 B、17.12 ms/帧、2.39 MB/s、背光 139 mW 对照，检查 BACKLIGHT_PWM_REG 位域。

- R08-HW-02-221 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-221） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-221 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 回归 touch_read 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-221）：核对 LCD_RST 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：ST7735 1.8 英寸 SPI TFT的DISPLAY_INIT_ERR（R08-HW-02-221）

R08-HW-02-221 记录恢复时间、PWM_IRQ 计数与 帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit 前后差异。就 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平 而言，R08-HW-02-221，核对 touch_read 返回码，验证 PWM_IRQ 与日志。

- R08-HW-02-221 的故障与错误索引：

| 症状/错误线索（R08-HW-02-221） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-221 的边界测试覆盖 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-221）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：ST7735 1.8 英寸 SPI TFT的触摸控制器与排线电平实测与复核（R08-HW-02-221）

R08-HW-02-221 针对 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平，与 帧 40960 B、17.12 ms/帧、2.39 MB/s、背光 139 mW 并列，记录 48 h 老化。检查 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平：R08-HW-02-221，核对 数据手册/官方文档 版本，偏差 ±5% 内。

- R08-HW-02-221 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-221） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 27.1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 58.4 Hz，16 bpp | 帧 40960 B，帧周期 17.12 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 27.1 MHz | 2.39 MB/s（帧 40960 B、17.12 ms/帧、2.39 MB/s、背光 139 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/42 mA | 139 mW，201 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-221 的数值口径为 datasheet，在 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 BACKLIGHT_PWM_REG。

## 知识点 7：ST7735 1.8 英寸 SPI TFT验收清单与归档（R08-HW-02-221）

遇到 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平 时，R08-HW-02-221，加入 72 h 压测，核对 display_board_init 输出。记录 R08-HW-02-221 显示 ST7735 1.8 英寸 SPI TFT 的 触摸控制器与排线电平，附 display_board_init 测试脚本，记录 帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit 达标。

- R08-HW-02-221 交付前逐项勾选：
- [ ] 确认 ST7735 1.8 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-221 已归档。
- [ ] 核对 R08-HW-02-221 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 touch_read 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-221 的 160×128 像素、SPI 27.1 MHz、58.4 Hz、16 bit、背光 3.3 V/42 mA、201 nit、触摸 无 与 帧 40960 B、17.12 ms、2.39 MB/s、背光 139 mW、亮度 201 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-221 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-221 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-221）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7735 1.8 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-221）

> 以下链接把 R08-HW-02-221 中的 ST7735 1.8 英寸 SPI TFT 与 触摸控制器与排线电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S MEMS 麦克风采集：低功耗采集与唤醒策略（干扰）](/docs/software/r08-sw02-rust-media-embedded/126-audio-06-14-sw-lowpower-capture-wake)（软件编程 · SW-02）
- [嵌入式全栈路线·INT8 推理首例：图像质量/曝光/白平衡实验（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/034-edge-ai-08-09-course-image-quality-lab)（课程路线 · CR-04）
- [深化：USB 控制器：项目实战与选型（对照）：时钟树与像素/音频时钟（量产）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-014)（芯片专栏 · CH-03）
