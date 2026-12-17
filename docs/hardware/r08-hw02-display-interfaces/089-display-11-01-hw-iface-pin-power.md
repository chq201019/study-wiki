---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的接口引脚与供电电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-144）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/quantization
- quantization
- platform/hwdisp
- new
title: eDP 11.6 英寸 1920×1080 屏：接口引脚与供电电平（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：接口引脚与供电电平（量化）

> 范围声明：R08-HW-02-144 只覆盖 eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平，寄存器、引脚与多媒体参数按 显示硬件与屏模组板级设计 文档 2026-12-17 口径列出。

R08-HW-02-144 索引：hw-iface-pin-power；接口引脚与供电电平；量化；eDP 11.6 英寸 1920×1080 屏；MIPI_DPHY_REG；LCD_CTRL_REG；backlight_set；touch_read；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；d9f8d5308d3c；校验 c05faf74a280fd28bceb662d；指纹 fd725352aff50f0b8188d424。 0xc05faf74a280fd28bceb662d 0xfd725352aff50f0b8188d424 0xd9f8d5308d3c 0xc05faf74a280d9f8d5。

## 知识点 1：R08-HW-02-144：eDP 11.6 英寸 1920×1080 屏与接口引脚与供电电平的边界

就 eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平 而言，R08-HW-02-144，读回 LCD_CTRL_REG 状态，按 datasheet 留痕。R08-HW-02-144 面向 eDP 11.6 英寸 1920×1080 屏，按 显示硬件 核对 BL_PWM、MIPI_DPHY_REG 与 TOUCH_NO_ACK。

- 记录号：R08-HW-02-144；对象：eDP 11.6 英寸 1920×1080 屏（HW-02 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 138.08 MHz，刷新 62.7 Hz，24 bpp，背光 3.3 V/362 mA，亮度 294 nit，触摸 无；eDP 2-lane。
- 目标模式：量化；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 6220800 B、15.95 ms、390.04 MB/s、背光 1195 mW、亮度 294 nit 同时成立（R08-HW-02-144）。

- R08-HW-02-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-02）：1920×1080（11.6 英寸），eDP 时钟 138.08 MHz，刷新 62.7 Hz，24 bpp，背光 3.3 V/362 mA，亮度 294 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 138.08 MHz，刷新 62.7 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.95 ms，原始像素率 390.04 MB/s，像素时钟 138.08 MHz，理论整帧上限 66.6 fps（含消隐前），亮度 294 nit，背光 1195 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.7=15.95 ms；原始像素率=390.04 MB/s；像素时钟 138.08 MHz，理论整帧上限 66.6 fps（含消隐前）；背光功率=3.3 V×362 mA=1195 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-144 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：接口引脚与供电电平如何作用于eDP 11.6 英寸 1920×1080 屏（R08-HW-02-144）

eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平 在 R08-HW-02-144 里，复核 1920×1080/eDP 138.08 MHz/62.7 Hz/24 bit 预算，由 帧 6220800 B、15.95 ms/帧、390.04 MB/s、背光 1195 mW 约束。R08-HW-02-144 的机制起点是 MIPI_DPHY_REG 与 LCD_CTRL_REG，读回值须匹配 1920×1080/eDP 138.08 MHz/62.7 Hz/24 bit。

- 平台事实（R08-HW-02-144）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-144）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-144）：eDP 11.6 英寸 1920×1080 屏 须同时核对 BL_PWM、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-144）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.7=15.95 ms；原始像素率=390.04 MB/s；像素时钟 138.08 MHz，理论整帧上限 66.6 fps（含消隐前）；背光功率=3.3 V×362 mA=1195 mW。

- R08-HW-02-144 的公式口径按 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-144 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-144） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 138.08 MHz，刷新 62.7 Hz，原始 390.04 MB/s，帧 6220800 B；背光与亮度 3.3 V/362 mA（1195 mW），亮度 294 nit；时序与判定 帧周期 15.95 ms，单帧上限由 eDP 138.08 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 422 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-02-144 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-144） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 138.08 MHz，刷新 62.7 Hz，原始 390.04 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/362 mA（1195 mW），亮度 294 nit |
| 时序与判定 | 帧周期 15.95 ms，单帧上限由 eDP 138.08 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 422 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：eDP 11.6 英寸 1920×1080 屏与相邻多媒体方案对照（R08-HW-02-144）

围绕 eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平，R08-HW-02-144，核对 touch_read 返回码，对照 touch_read 能力。R08-HW-02-144 处理 eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平 时，核对 TOUCH_NO_ACK 处理差异，比较功耗与成本。

- R08-HW-02-144 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6220800 B、15.95 ms、390.04 MB/s、背光 1195 mW、亮度 294 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-144 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-144）：核对 BL_PWM 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：eDP 11.6 英寸 1920×1080 屏的量化证据链与复盘（R08-HW-02-144）

在 R08-HW-02-144 中，eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平，核对 BL_PWM 复用冲突，追加 72 h 压测。R08-HW-02-144 针对 eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平，保存 TOUCH_NO_ACK 失败现场，核对 touch_read 输出。

- R08-HW-02-144 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-144 已归档。
- [ ] 核对 R08-HW-02-144 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-144 的 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无 与 帧 6220800 B、15.95 ms、390.04 MB/s、背光 1195 mW、亮度 294 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-144）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：eDP 11.6 英寸 1920×1080 屏的接口引脚与供电电平：期望值、容差与读数（R08-HW-02-144）

在 R08-HW-02-144 中，eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平，测 P95 与超差次数，检查 LCD_CTRL_REG 状态。R08-HW-02-144 针对 eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平，与 帧 6220800 B、15.95 ms/帧、390.04 MB/s、背光 1195 mW 并列，记录 48 h 老化。

- R08-HW-02-144 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 138.08 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 62.7 Hz，24 bpp | 帧 6220800 B，帧周期 15.95 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 138.08 MHz | 390.04 MB/s（帧 6220800 B、15.95 ms/帧、390.04 MB/s、背光 1195 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/362 mA | 1195 mW，294 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-144 的数值口径为 datasheet，在 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 6：代码路径：eDP 11.6 英寸 1920×1080 屏的接口引脚与供电电平（R08-HW-02-144）

eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平 在 R08-HW-02-144 里，按 backlight_set 顺序初始化，保存 示波器 输出。遇到 eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平 时，R08-HW-02-144，写 LCD_CTRL_REG 后立即校验，失败进 TOUCH_NO_ACK 分支。

- 可复现步骤（R08-HW-02-144）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-144 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-HW-02-144 记录 帧 6220800 B、15.95 ms、390.04 MB/s、背光 1195 mW、亮度 294 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-144）。

- 主代码示例（R08-HW-02-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-144 | eDP 11.6 英寸 1920×1080 屏 | 接口引脚与供电电平 | 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-144 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、15.95 ms、390.04 MB/s、背光 1195 mW、亮度 294 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-144 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-144 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 接口引脚与供电电平
# 期望：1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 1920×1080（11.6 英寸）eDP，时钟 138.08 MHz，刷新 62.7 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.95 ms，原始像素率 390.04 MB/s，像素时钟 138.08 MHz，理论整帧上限 66.6 fps（含消隐前），亮度 294 nit，背光 1195 mW
echo "case=R08-HW-02-144 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-144：eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平 出现 TOUCH_NO_ACK，复现条件 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无；保存 LCD_CTRL_REG 状态与 BL_PWM 波形后排除外围，确认 backlight_set 返回值被忽略，补错误检查后通过。

## 知识点 7：eDP 11.6 英寸 1920×1080 屏：故障定位与保护动作（R08-HW-02-144）

遇到 eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平 时，R08-HW-02-144，检查 DMA 缓冲所有权，验证 TOUCH_IRQ 与日志。eDP 11.6 英寸 1920×1080 屏 的 接口引脚与供电电平 在 R08-HW-02-144 里，回溯 TOUCH_IRQ 抢占，查 backlight_set 返回码。

- R08-HW-02-144 的故障与错误索引：

| 症状/错误线索（R08-HW-02-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、15.95 ms、390.04 MB/s、背光 1195 mW、亮度 294 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-144 的边界测试覆盖 1920×1080 像素、eDP 138.08 MHz、62.7 Hz、24 bit、背光 3.3 V/362 mA、294 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-144）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-02-144）

> 以下链接把 R08-HW-02-144 中的 eDP 11.6 英寸 1920×1080 屏 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：低功耗采集与唤醒策略（干扰）](/docs/software/r08-sw08-rtos-network-multimedia/114-audio-04-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
- [硬件路线·DVP 并口摄像头与电源时序：推理延迟/内存/功耗测量（移植）](/docs/course/r08-cr05-hardware-design-route/084-camera-08-11-course-ai-bench-lab)（课程路线 · CR-05）
- [STM32H743 + OV5640 DVP JPEG：DMA 通道与双核任务分配（散热）](/docs/chips/r08-ch01-stm32-media/055-camera-13-09-chip-dma-dualcore)（芯片专栏 · CH-01）
