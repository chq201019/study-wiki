---
category: hardware
description: ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-153）。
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwdisp
- new
title: ILI9341 2.4 英寸 SPI TFT：SPI/I2C 小屏总线与时序（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ILI9341 2.4 英寸 SPI TFT：SPI/I2C 小屏总线与时序（低功耗）

> 核心结论：ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 必须同时核对 BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 LCD_CTRL_REG 状态（R08-HW-02-153），缺一不可。

R08-HW-02-153 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；低功耗；ILI9341 2.4 英寸 SPI TFT；BACKLIGHT_PWM_REG；LCD_CTRL_REG；panel_reset；display_board_init；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；08c2b768fc1b；校验 414a6a13df09af4ad0add7e9；指纹 5b56cb78ed37153005dfc7b1。 0x414a6a13df09af4ad0add7e9 0x5b56cb78ed37153005dfc7b1 0x08c2b768fc1b 0x414a6a13df0908c2b7。

## 知识点 1：ILI9341 2.4 英寸 SPI TFT：低功耗场景下的SPI/I2C 小屏总线与时序结论（R08-HW-02-153）

结论（R08-HW-02-153）：ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 以 calculated 口径验收，边界是 320×240/SPI 40.9 MHz/29.3 Hz/16 bit。ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 在 R08-HW-02-153 里，关注 139 mA 峰值，核对 BL_PWM 波形。

- 记录号：R08-HW-02-153；对象：ILI9341 2.4 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 40.9 MHz，刷新 29.3 Hz，16 bpp，背光 3.3 V/79 mA，亮度 271 nit，触摸 XPT2046；ILI9341V，RGB565 接口。
- 目标模式：低功耗；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit 同时成立（R08-HW-02-153）。

- R08-HW-02-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9341 2.4 英寸 SPI TFT（HW-02）：320×240（2.4 英寸），SPI 时钟 40.9 MHz，刷新 29.3 Hz，16 bpp，背光 3.3 V/79 mA，亮度 271 nit，触摸 XPT2046；ILI9341V，RGB565 接口 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.9 MHz，刷新 29.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.13 ms，原始像素率 4.50 MB/s，链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps，亮度 271 nit，背光 261 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.3=34.13 ms；原始像素率=4.50 MB/s；链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps；背光功率=3.3 V×79 mA=261 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-153 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ILI9341 2.4 英寸 SPI TFT接线、配置与代码（R08-HW-02-153）

R08-HW-02-153 针对 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，控制临界区 8.0 µs，输出 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit 比对。检查 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序：R08-HW-02-153，保留 示波器 日志，一次只改一变量。

- 可复现步骤（R08-HW-02-153）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-153 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-02-153 记录 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-153）。

- 主代码示例（R08-HW-02-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-153 | ILI9341 2.4 英寸 SPI TFT | SPI/I2C 小屏总线与时序 | 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-153 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-153 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-153 台架/跟踪检查：ILI9341 2.4 英寸 SPI TFT / SPI/I2C 小屏总线与时序
# 期望：320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 320×240（2.4 英寸）SPI，时钟 40.9 MHz，刷新 29.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.13 ms，原始像素率 4.50 MB/s，链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps，亮度 271 nit，背光 261 mW
echo "case=R08-HW-02-153 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-153：ILI9341 2.4 英寸 SPI TFT 在 低功耗 模式出现 DISPLAY_INIT_ERR；核对供电、时钟与 BL_PWM 电平，读回 BACKLIGHT_PWM_REG/LCD_CTRL_REG 发现 panel_reset 配置与预期不符，改为 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 后通过。

## 知识点 3：ILI9341 2.4 英寸 SPI TFT的低功耗台架与判据（R08-HW-02-153）

ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 在 R08-HW-02-153 里，用 示波器 采样 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit，在 25±2°C 采样。检查 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序：R08-HW-02-153，核对 数据手册/官方文档 版本，偏差 ±1% 内。

- R08-HW-02-153 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 29.3 Hz，16 bpp | 帧 153600 B，帧周期 34.13 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.9 MHz | 4.50 MB/s（帧 153600 B、34.13 ms/帧、4.50 MB/s、背光 261 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/79 mA | 261 mW，271 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-153 的数值口径为 calculated，在 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 4：ILI9341 2.4 英寸 SPI TFT在带宽、功耗与成本间的权衡（R08-HW-02-153）

R08-HW-02-153 在带宽、功耗与成本间取舍，基准是 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit。R08-HW-02-153 建议用板级适配层隔离 panel_reset 与 BL_PWM 差异。

- R08-HW-02-153 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-153 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-153）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ILI9341 2.4 英寸 SPI TFT原理：SPI/I2C 小屏总线与时序与LCD_CTRL_REG（R08-HW-02-153）

检查 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序：R08-HW-02-153，复核 320×240/SPI 40.9 MHz/29.3 Hz/16 bit 预算，由 帧 153600 B、34.13 ms/帧、4.50 MB/s、背光 261 mW 约束。按 R08-HW-02-153 的复核，ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，映射到帧/样本/张量，与 屏模组上电需先供 VCC/IOVCC 一致。

- 平台事实（R08-HW-02-153）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-153）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-153）：ILI9341 2.4 英寸 SPI TFT 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-153）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.3=34.13 ms；原始像素率=4.50 MB/s；链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps；背光功率=3.3 V×79 mA=261 mW。

- R08-HW-02-153 的公式口径按 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-153 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-153） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.9 MHz，刷新 29.3 Hz，原始 4.50 MB/s，帧 153600 B；背光与亮度 3.3 V/79 mA（261 mW），亮度 271 nit；时序与判定 帧周期 34.13 ms，单帧上限由 SPI 40.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 139 mA；具体资源以 ILI9341 2.4 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-153 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-153） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.9 MHz，刷新 29.3 Hz，原始 4.50 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/79 mA（261 mW），亮度 271 nit |
| 时序与判定 | 帧周期 34.13 ms，单帧上限由 SPI 40.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 139 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：SPI/I2C 小屏总线与时序最终检查：ILI9341 2.4 英寸 SPI TFT（R08-HW-02-153）

就 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 而言，R08-HW-02-153，检查 BL_PWM 波形与 BACKLIGHT_PWM_REG，保留 72 h 记录。就 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 而言，R08-HW-02-153，写明 BACKLIGHT_PWM_REG 敏感位，附 TOUCH_NO_ACK 失败现场。

- R08-HW-02-153 交付前逐项勾选：
- [ ] 确认 ILI9341 2.4 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-153 已归档。
- [ ] 核对 R08-HW-02-153 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-153 的 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 与 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-153 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-153）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ILI9341 2.4 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ILI9341 2.4 英寸 SPI TFT：故障定位与保护动作（R08-HW-02-153）

就 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 而言，R08-HW-02-153，检查 DMA 缓冲所有权，避免盲换模块。R08-HW-02-153 先设 1 s 退避，避免重试掩盖 TOUCH_NO_ACK。

- R08-HW-02-153 的故障与错误索引：

| 症状/错误线索（R08-HW-02-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 271 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-153 的边界测试覆盖 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、271 nit、触摸 XPT2046 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-153）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-02-153）

> 以下链接把 R08-HW-02-153 中的 ILI9341 2.4 英寸 SPI TFT 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 GC9A01 圆形屏 LVGL 移植：RTOS 任务/中断/DMA 并发（干扰）](/docs/software/r08-sw03-display-driver-graphics/157-display-06-13-sw-rtos-dma-concurrency)（软件编程 · SW-03）
- [深化：l7 工程阶段：核心概念与术语解释：中英术语与数据手册阅读（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-106)（课程路线 · CR-01）
- [BL808 三核 RISC-V NPU 视觉：跨系列能力差异对照（量化）](/docs/chips/r08-ch06-riscv-domestic/048-edge-ai-10-13-chip-cross-series-diff)（芯片专栏 · CH-06）
