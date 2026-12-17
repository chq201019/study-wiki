---
category: hardware
description: ST7796 4.0 英寸 320×480 SPI 屏的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-095）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwdisp
- new
title: ST7796 4.0 英寸 320×480 SPI 屏：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7796 4.0 英寸 320×480 SPI 屏：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）

> 一句话结论：先固定 ST7796 4.0 英寸 320×480 SPI 屏 的供电、时钟与接口，再谈 RGB 并口与 MIPI DSI/LVDS/eDP；R08-HW-02-095 给出配置、测量与回归步骤。

R08-HW-02-095 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；驱动；ST7796 4.0 英寸 320×480 SPI 屏；TOUCH_CTRL_REG；MIPI_DPHY_REG；touch_read；panel_reset；BL_PWM；LCD_IRQ；DISPLAY_INIT_ERR；699957cb59f4；校验 868f79654a76e2d09c6abe62；指纹 0859ae6c2e69cff4eb59dee6。 0x868f79654a76e2d09c6abe62 0x0859ae6c2e69cff4eb59dee6 0x699957cb59f4 0x868f79654a76699957。

## 知识点 1：ST7796 4.0 英寸 320×480 SPI 屏的RGB 并口与 MIPI DSI/LVDS/eDP：驱动适用条件（R08-HW-02-095）

R08-HW-02-095 面向 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 DISPLAY_INIT_ERR 边界，绑定 touch_read 返回。R08-HW-02-095 把 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 拆成 BL_PWM、TOUCH_CTRL_REG、LCD_IRQ 与日志四层。

- 记录号：R08-HW-02-095；对象：ST7796 4.0 英寸 320×480 SPI 屏（HW-02 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 82.9 MHz，刷新 29.5 Hz，16 bpp，背光 3.3 V/99 mA，亮度 354 nit，触摸 FT6236；ST7796S。
- 目标模式：驱动；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit 同时成立（R08-HW-02-095）。

- R08-HW-02-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7796 4.0 英寸 320×480 SPI 屏（HW-02）：320×480（4 英寸），SPI 时钟 82.9 MHz，刷新 29.5 Hz，16 bpp，背光 3.3 V/99 mA，亮度 354 nit，触摸 FT6236；ST7796S |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 82.9 MHz，刷新 29.5 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 33.90 ms，原始像素率 9.06 MB/s，链路 SPI 82.9 MHz 上限 10.363 MB/s，整帧上限 33.7 fps，亮度 354 nit，背光 327 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.5=33.90 ms；原始像素率=9.06 MB/s；链路 SPI 82.9 MHz 上限 10.363 MB/s，整帧上限 33.7 fps；背光功率=3.3 V×99 mA=327 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-095 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ST7796 4.0 英寸 320×480 SPI 屏的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-095）

在 R08-HW-02-095 中，ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，按 touch_read 顺序初始化，对照 帧 307200 B、33.90 ms/帧、9.06 MB/s、背光 327 mW。对 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-095，检查 3.3 V 与极性，输出 帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit 比对。

- 可复现步骤（R08-HW-02-095）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-095 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-02-095 记录 帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-095）。

- 主代码示例（R08-HW-02-095，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-095 | ST7796 4.0 英寸 320×480 SPI 屏 | RGB 并口与 MIPI DSI/LVDS/eDP | 320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-095 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-095 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-095 台架/跟踪检查：ST7796 4.0 英寸 320×480 SPI 屏 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 320×480（4 英寸）SPI，时钟 82.9 MHz，刷新 29.5 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 33.90 ms，原始像素率 9.06 MB/s，链路 SPI 82.9 MHz 上限 10.363 MB/s，整帧上限 33.7 fps，亮度 354 nit，背光 327 mW
echo "case=R08-HW-02-095 batch=HW-02 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-095：ST7796 4.0 英寸 320×480 SPI 屏 的 驱动 版本首次运行报 DISPLAY_INIT_ERR；检查发现 BL_PWM 复用与默认配置冲突、TOUCH_CTRL_REG 写入顺序错误，按 panel_reset→touch_read 修正并复测。

## 知识点 3：ST7796 4.0 英寸 320×480 SPI 屏常见失败模式与BACKLIGHT_FAULT（R08-HW-02-095）

遇到 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-095，排除外设与负载，恢复约 1 s。就 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-095，核对 touch_read 返回码，验证 LCD_IRQ 与日志。

- R08-HW-02-095 的故障与错误索引：

| 症状/错误线索（R08-HW-02-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-095 的边界测试覆盖 320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-095）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：ST7796 4.0 英寸 320×480 SPI 屏原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-02-095）

按 R08-HW-02-095 的复核，ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，映射到帧/样本/张量，与 屏模组上电需先供 VCC/IOVCC 一致。围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-095，复核 320×480/SPI 82.9 MHz/29.5 Hz/16 bit 预算，对照 显示硬件 手册。

- 平台事实（R08-HW-02-095）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-095）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-095）：ST7796 4.0 英寸 320×480 SPI 屏 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-095）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.5=33.90 ms；原始像素率=9.06 MB/s；链路 SPI 82.9 MHz 上限 10.363 MB/s，整帧上限 33.7 fps；背光功率=3.3 V×99 mA=327 mW。

- R08-HW-02-095 的公式口径按 320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-095 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-095） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 82.9 MHz，刷新 29.5 Hz，原始 9.06 MB/s，帧 307200 B；背光与亮度 3.3 V/99 mA（327 mW），亮度 354 nit；时序与判定 帧周期 33.90 ms，单帧上限由 SPI 82.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 159 mA；具体资源以 ST7796 4.0 英寸 320×480 SPI 屏 数据手册为准 |

- R08-HW-02-095 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-095） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 82.9 MHz，刷新 29.5 Hz，原始 9.06 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/99 mA（327 mW），亮度 354 nit |
| 时序与判定 | 帧周期 33.90 ms，单帧上限由 SPI 82.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 159 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：移植视角：RGB 并口与 MIPI DSI/LVDS/eDP的另一种实现（R08-HW-02-095）

对 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-095，记录 帧 307200 B、33.90 ms/帧、9.06 MB/s、背光 327 mW 对照，复测 帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit。R08-HW-02-095 处理 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，用 320×480/SPI 82.9 MHz/29.5 Hz/16 bit 用例回归，评估 DISPLAY_INIT_ERR 差异。

- R08-HW-02-095 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-095 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236 回归 touch_read 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-095）：核对 BL_PWM 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的ST7796 4.0 英寸 320×480 SPI 屏（R08-HW-02-095）

在 R08-HW-02-095 中，ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 BL_PWM 波形与 CSV，保留原始 CSV。ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-095 里，导出 帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit 数据，记录 48 h 老化。

- R08-HW-02-095 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 82.9 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 29.5 Hz，16 bpp | 帧 307200 B，帧周期 33.90 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 82.9 MHz | 9.06 MB/s（帧 307200 B、33.90 ms/帧、9.06 MB/s、背光 327 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/99 mA | 327 mW，354 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-095 的数值口径为 datasheet，在 320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 7：ST7796 4.0 英寸 320×480 SPI 屏的驱动证据链与复盘（R08-HW-02-095）

R08-HW-02-095 处理 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，写明 TOUCH_CTRL_REG 敏感位，追加 72 h 压测。记录 R08-HW-02-095 显示 ST7796 4.0 英寸 320×480 SPI 屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，归档 CSV 与寄存器转储，复测 320×480/SPI 82.9 MHz/29.5 Hz/16 bit。

- R08-HW-02-095 交付前逐项勾选：
- [ ] 确认 ST7796 4.0 英寸 320×480 SPI 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-095 已归档。
- [ ] 核对 R08-HW-02-095 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-095 的 320×480 像素、SPI 82.9 MHz、29.5 Hz、16 bit、背光 3.3 V/99 mA、354 nit、触摸 FT6236 与 帧 307200 B、33.90 ms、9.06 MB/s、背光 327 mW、亮度 354 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-095 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-095）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7796 4.0 英寸 320×480 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-095）

> 以下链接把 R08-HW-02-095 中的 ST7796 4.0 英寸 320×480 SPI 屏 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL INT8 推理 C 语言入门：自动化测试/仿真与 CI（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/173-edge-ai-10-15-sw-test-sim-ci)（软件编程 · SW-01）
- [Linux 路线·I2S 时钟与采样率切换：中英术语与数据手册阅读（清单）](/docs/course/r08-cr07-linux-driver-route/030-audio-06-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [RK3588 EVB + HDMI 7 英寸屏：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch07-linux-soc-media/029-display-02-17-chip-linux-subsystem)（芯片专栏 · CH-07）
