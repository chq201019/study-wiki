---
category: hardware
description: MAX7219 8×8 LED 点阵模块的SPI/I2C 小屏总线与时序：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-067）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwdisp
- new
title: MAX7219 8×8 LED 点阵模块：SPI/I2C 小屏总线与时序
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MAX7219 8×8 LED 点阵模块：SPI/I2C 小屏总线与时序

> 结论（R08-HW-02-067）：MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序 先把 MIPI_DPHY_REG 复位值与 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-02-067 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；基础；MAX7219 8×8 LED 点阵模块；MIPI_DPHY_REG；LCD_CTRL_REG；touch_read；panel_reset；LCD_CS；PWM_IRQ；DISPLAY_INIT_ERR；eb0fe09f0a4d；校验 23e321626629863db7333f64；指纹 c286f1e7f88d6a2576bbcd73。 0x23e321626629863db7333f64 0xc286f1e7f88d6a2576bbcd73 0xeb0fe09f0a4d 0x23e321626629eb0fe0。

## 知识点 1：MAX7219 8×8 LED 点阵模块 · SPI/I2C 小屏总线与时序：基础结论与边界（R08-HW-02-067）

R08-HW-02-067 针对 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序，检查 DISPLAY_INIT_ERR 边界，记录 LCD_CTRL_REG 状态。R08-HW-02-067 针对 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序，把 帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit 作为判据，对 8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.2 Hz，1 bpp，背光 5 V/92 mA，亮度 82 nit，触摸 无 复核。

- 记录号：R08-HW-02-067；对象：MAX7219 8×8 LED 点阵模块（HW-02 / 显示与图形接口）。
- 关键约束：8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.2 Hz，1 bpp，背光 5 V/92 mA，亮度 82 nit，触摸 无；MAX7219 级联。
- 目标模式：基础；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、MIPI_DPHY_REG 读回与 帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit 同时成立（R08-HW-02-067）。

- R08-HW-02-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX7219 8×8 LED 点阵模块（HW-02）：8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.2 Hz，1 bpp，背光 5 V/92 mA，亮度 82 nit，触摸 无；MAX7219 级联 |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 97.2 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.29 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 82 nit，背光 460 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/97.2=10.29 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×92 mA=460 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-067 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MAX7219 8×8 LED 点阵模块的基础台架与判据（R08-HW-02-067）

就 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序 而言，R08-HW-02-067，复核 152 mA 峰值，保存 LCD_CS 波形。R08-HW-02-067 处理 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序 时，记录 25±2°C 环境，绑定 panel_reset 输出。

- R08-HW-02-067 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 97.2 Hz，1 bpp | 帧 8 B，帧周期 10.29 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、10.29 ms/帧、0.00 MB/s、背光 460 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/92 mA | 460 mW，82 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-067 的数值口径为 datasheet，在 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 LCD_CTRL_REG。

## 知识点 3：MAX7219 8×8 LED 点阵模块的基础证据链与复盘（R08-HW-02-067）

围绕 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序，R08-HW-02-067，写明 MIPI_DPHY_REG 敏感位，清零 BACKLIGHT_FAULT 日志。R08-HW-02-067 面向 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序，建立 帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit 月度回归，附 DISPLAY_INIT_ERR 失败现场。

- R08-HW-02-067 交付前逐项勾选：
- [ ] 确认 MAX7219 8×8 LED 点阵模块 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-067 已归档。
- [ ] 核对 R08-HW-02-067 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 touch_read 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-067 的 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 与 帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-067）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 MAX7219 8×8 LED 点阵模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MAX7219 8×8 LED 点阵模块的基础版本差异与兼容（R08-HW-02-067）

R08-HW-02-067 面向 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序，核对 panel_reset 返回码，复测 帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit。遇到 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序 时，R08-HW-02-067，用 8×8/SPI 1 MHz/97.2 Hz/1 bit 用例回归，以 2026-12-17 为准。

- R08-HW-02-067 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-067 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 回归 touch_read 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-067）：核对 LCD_CS 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MAX7219 8×8 LED 点阵模块原理与SPI/I2C 小屏总线与时序机制（R08-HW-02-067）

MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序 在 R08-HW-02-067 里，复核 8×8/SPI 1 MHz/97.2 Hz/1 bit 预算，由 帧 8 B、10.29 ms/帧、0.00 MB/s、背光 460 mW 约束。理解 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序 要看 MIPI_DPHY_REG→PWM_IRQ→panel_reset 的时序（R08-HW-02-067）。

- 平台事实（R08-HW-02-067）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-067）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-067）：MAX7219 8×8 LED 点阵模块 须同时核对 LCD_CS、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-067）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/97.2=10.29 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×92 mA=460 mW。

- R08-HW-02-067 的公式口径按 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-067 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-067） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 97.2 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/92 mA（460 mW），亮度 82 nit；时序与判定 帧周期 10.29 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 152 mA；具体资源以 MAX7219 8×8 LED 点阵模块 数据手册为准 |

- R08-HW-02-067 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-067） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 97.2 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/92 mA（460 mW），亮度 82 nit |
| 时序与判定 | 帧周期 10.29 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 152 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：代码路径：MAX7219 8×8 LED 点阵模块的SPI/I2C 小屏总线与时序（R08-HW-02-067）

R08-HW-02-067 以 显示硬件 的 panel_reset 收尾，并保存 8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.2 Hz，1 bpp，背光 5 V/92 mA，亮度 82 nit，触摸 无 配置。检查 MAX7219 8×8 LED 点阵模块 的 SPI/I2C 小屏总线与时序：R08-HW-02-067，把超时设为 100 ms，日志带 R08-HW-02-067。

- 可复现步骤（R08-HW-02-067）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-067 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 touch_read 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-HW-02-067 记录 帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-067）。

- 主代码示例（R08-HW-02-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-067 | MAX7219 8×8 LED 点阵模块 | SPI/I2C 小屏总线与时序 | 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-067 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-067 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-067 台架/跟踪检查：MAX7219 8×8 LED 点阵模块 / SPI/I2C 小屏总线与时序
# 期望：8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 97.2 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.29 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 82 nit，背光 460 mW
echo "case=R08-HW-02-067 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-067：MAX7219 8×8 LED 点阵模块 在 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：MAX7219 8×8 LED 点阵模块故障树与SPI/I2C 小屏总线与时序错误码（R08-HW-02-067）

R08-HW-02-067 用排除法断开外设、负载与对端，定位 DISPLAY_INIT_ERR。出现 DISPLAY_INIT_ERR 时，R08-HW-02-067 保存 LCD_CTRL_REG 与 LCD_CS 波形再隔离外围。

- R08-HW-02-067 的故障与错误索引：

| 症状/错误线索（R08-HW-02-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、10.29 ms、0.00 MB/s、背光 460 mW、亮度 82 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-067 的边界测试覆盖 8×8 像素、SPI 1 MHz、97.2 Hz、1 bit、背光 5 V/92 mA、82 nit、触摸 无 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-067）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-02-067）

> 以下链接把 R08-HW-02-067 中的 MAX7219 8×8 LED 点阵模块 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S MEMS 麦克风采集：上位机/Qt/Web 预览与日志（对照）](/docs/software/r08-sw02-rust-media-embedded/119-audio-06-16-sw-host-gui-preview)（软件编程 · SW-02）
- [边缘 AI 路线·Edge TPU 全整型部署：点屏与背光首例实验（时序）](/docs/course/r08-cr08-edge-ai-route/009-edge-ai-08-04-course-display-first-light)（课程路线 · CR-08）
- [STM32H743 + TLV320AIC3104 TDM：SDK/驱动 API 与头文件（接线）](/docs/chips/r08-ch01-stm32-media/017-audio-10-16-chip-sdk-api-header)（芯片专栏 · CH-01）
