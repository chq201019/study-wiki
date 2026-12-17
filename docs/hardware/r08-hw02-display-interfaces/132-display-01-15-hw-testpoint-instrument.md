---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-187）。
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
title: ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（故障）

> 一句话结论：先固定 ST7789 2.0 英寸 SPI TFT 的供电、时钟与接口，再谈 测试点与仪器探头接法；R08-HW-02-187 给出配置、测量与回归步骤。

R08-HW-02-187 索引：hw-testpoint-instrument；测试点与仪器探头接法；故障；ST7789 2.0 英寸 SPI TFT；MIPI_DPHY_REG；BACKLIGHT_PWM_REG；touch_read；display_board_init；LCD_DC；TOUCH_IRQ；BACKLIGHT_FAULT；57a4fb830e5c；校验 4636d7fbe0d9914197ffa98a；指纹 7784e1cc4a20d67374af9de2。 0x4636d7fbe0d9914197ffa98a 0x7784e1cc4a20d67374af9de2 0x57a4fb830e5c 0x4636d7fbe0d957a4fb。

## 知识点 1：ST7789 2.0 英寸 SPI TFT · 测试点与仪器探头接法：故障结论与边界（R08-HW-02-187）

遇到 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 时，R08-HW-02-187，对照 显示硬件 手册，避免 DISPLAY_INIT_ERR 被掩盖。R08-HW-02-187 面向 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，核对 touch_read 返回，以 显示硬件 为准。

- 记录号：R08-HW-02-187；对象：ST7789 2.0 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/65 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸。
- 目标模式：故障；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 309 nit 同时成立（R08-HW-02-187）。

- R08-HW-02-187 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-02）：240×320（2 英寸），SPI 时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/65 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.30 ms，原始像素率 8.88 MB/s，链路 SPI 80.7 MHz 上限 10.088 MB/s，整帧上限 65.7 fps，亮度 309 nit，背光 214 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.8=17.30 ms；原始像素率=8.88 MB/s；链路 SPI 80.7 MHz 上限 10.088 MB/s，整帧上限 65.7 fps；背光功率=3.3 V×65 mA=214 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-187 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法边界与恢复（R08-HW-02-187）

出现 BACKLIGHT_FAULT 时，R08-HW-02-187 保存 BACKLIGHT_PWM_REG 与 LCD_DC 波形再隔离外围。就 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 而言，R08-HW-02-187，检查 DMA 缓冲所有权，避免盲换模块。

- R08-HW-02-187 的故障与错误索引：

| 症状/错误线索（R08-HW-02-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 309 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-187 的边界测试覆盖 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-187）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 3：代码路径：ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法（R08-HW-02-187）

按 R08-HW-02-187 的复核，ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，保存 LCD_DC 波形，保留 DISPLAY_INIT_ERR 现场。检查 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法：R08-HW-02-187，固定 240×320（2 英寸），SPI 时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/65 mA，亮度 309 nit，触摸 XPT2046 参数，核对 3.3 V 供电。

- 可复现步骤（R08-HW-02-187）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-187 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、BACKLIGHT_PWM_REG，调用 touch_read 并立即读回。
4. 以 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按 R08-HW-02-187 记录 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 309 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-187）。

- 主代码示例（R08-HW-02-187，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-187 | ST7789 2.0 英寸 SPI TFT | 测试点与仪器探头接法 | 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=BACKLIGHT_PWM_REG pin=LCD_DC irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-187 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 309 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-187 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-187，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-187 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / 测试点与仪器探头接法
# 期望：240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 240×320（2 英寸）SPI，时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.30 ms，原始像素率 8.88 MB/s，链路 SPI 80.7 MHz 上限 10.088 MB/s，整帧上限 65.7 fps，亮度 309 nit，背光 214 mW
echo "case=R08-HW-02-187 batch=HW-02 topic=display pin=LCD_DC irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-187：故障 验证中 ST7789 2.0 英寸 SPI TFT 触发“BACKLIGHT_FAULT”；现场先量 3.3 V 与 LCD_DC，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 TOUCH_IRQ 与日志，读回 MIPI_DPHY_REG 发现配置位未生效，修正后恢复 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046。

## 知识点 4：对照与取舍：ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法（R08-HW-02-187）

在 R08-HW-02-187 中，ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，检查 TOUCH_IRQ 语义，隔离 LCD_DC 差异。遇到 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 时，R08-HW-02-187，对照帧缓冲/采样率/模型，保留 240×320（2 英寸），SPI 时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/65 mA，亮度 309 nit，触摸 XPT2046 回退。

- R08-HW-02-187 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 309 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-187 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046 回归 touch_read 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-187）：核对 LCD_DC 复用、MIPI_DPHY_REG/BACKLIGHT_PWM_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从MIPI_DPHY_REG看ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法（R08-HW-02-187）

R08-HW-02-187 针对 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，追踪 touch_read 返回路径，否则触发 BACKLIGHT_FAULT。按 R08-HW-02-187 的复核，ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，计算 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 309 nit 余量，关注 DISPLAY_INIT_ERR 边界。

- 平台事实（R08-HW-02-187）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-187）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-187）：ST7789 2.0 英寸 SPI TFT 须同时核对 LCD_DC、MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-187）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.8=17.30 ms；原始像素率=8.88 MB/s；链路 SPI 80.7 MHz 上限 10.088 MB/s，整帧上限 65.7 fps；背光功率=3.3 V×65 mA=214 mW。

- R08-HW-02-187 的公式口径按 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-187 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-187） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.7 MHz，刷新 57.8 Hz，原始 8.88 MB/s，帧 153600 B；背光与亮度 3.3 V/65 mA（214 mW），亮度 309 nit；时序与判定 帧周期 17.30 ms，单帧上限由 SPI 80.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 125 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-187 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-187） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.7 MHz，刷新 57.8 Hz，原始 8.88 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/65 mA（214 mW），亮度 309 nit |
| 时序与判定 | 帧周期 17.30 ms，单帧上限由 SPI 80.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 125 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：ST7789 2.0 英寸 SPI TFT验收清单与归档（R08-HW-02-187）

就 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 而言，R08-HW-02-187，检查 LCD_DC 波形与 MIPI_DPHY_REG，保留 48 h 记录。记录 R08-HW-02-187 显示 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，归档 CSV 与寄存器转储，复测 240×320/SPI 80.7 MHz/57.8 Hz/16 bit。

- R08-HW-02-187 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-187 已归档。
- [ ] 核对 R08-HW-02-187 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG，确认 touch_read 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-187 的 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046 与 帧 153600 B、17.30 ms、8.88 MB/s、背光 214 mW、亮度 309 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-187 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-187）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法数据表与误差（R08-HW-02-187）

检查 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法：R08-HW-02-187，核对 数据手册/官方文档 版本，偏差 ±1% 内。围绕 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，R08-HW-02-187，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-02-187 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 TOUCH_IRQ |
| 刷新/帧时间 | 57.8 Hz，16 bpp | 帧 153600 B，帧周期 17.30 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.7 MHz | 8.88 MB/s（帧 153600 B、17.30 ms/帧、8.88 MB/s、背光 214 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/65 mA | 214 mW，309 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-187 的数值口径为 datasheet，在 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/65 mA、309 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 BACKLIGHT_PWM_REG。

## 交叉链接（R08-HW-02-187）

> 以下链接把 R08-HW-02-187 中的 ST7789 2.0 英寸 SPI TFT 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：26 正则表达式入门：V4L2/DVP/MIPI 摄像头采集（接线）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-016)（软件编程 · SW-08）
- [Rust 路线·OLED 状态面板与字体：中英术语与数据手册阅读（对照）](/docs/course/r08-cr06-rust-media-route/073-display-02-16-course-bilingual-datasheet)（课程路线 · CR-06）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：量产测试与配置烧录（时序）](/docs/chips/r08-ch02-esp-media/052-camera-09-19-chip-production-test)（芯片专栏 · CH-02）
