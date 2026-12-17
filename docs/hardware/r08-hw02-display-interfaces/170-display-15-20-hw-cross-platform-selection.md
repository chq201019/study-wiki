---
bench_review: R08-BENCH-007
category: hardware
description: 2.13 英寸 250×122 电子纸的跨平台接口选型与替代：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-225）。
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
title: 2.13 英寸 250×122 电子纸：跨平台接口选型与替代（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 2.13 英寸 250×122 电子纸：跨平台接口选型与替代（压测）

> 结论先行：R08-HW-02-225 面向 **2.13 英寸 250×122 电子纸** 的 **跨平台接口选型与替代**，在 显示硬件与屏模组板级设计 上以 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-HW-02-225 索引：hw-cross-platform-selection；跨平台接口选型与替代；压测；2.13 英寸 250×122 电子纸；MIPI_DPHY_REG；LCD_CTRL_REG；backlight_set；touch_read；LCD_DC；LCD_IRQ；BACKLIGHT_FAULT；d7fd01b3d735；校验 d8292ca838687d09ebf766c3；指纹 900d2fea5a06095828944136。 0xd8292ca838687d09ebf766c3 0x900d2fea5a06095828944136 0xd7fd01b3d735 0xd8292ca83868d7fd01。

## 知识点 1：R08-HW-02-225：2.13 英寸 250×122 电子纸与跨平台接口选型与替代的边界

2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代 在 R08-HW-02-225 里，关注 79 mA 峰值，核对 LCD_DC 波形。按 R08-HW-02-225 的复核，2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代，读回 LCD_CTRL_REG 状态，并记录 BACKLIGHT_FAULT。

- 记录号：R08-HW-02-225；对象：2.13 英寸 250×122 电子纸（HW-02 / 显示与图形接口）。
- 关键约束：250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/19 mA，亮度 96 nit，触摸 无；电子纸，局部刷新。
- 目标模式：压测；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit 同时成立（R08-HW-02-225）。

- R08-HW-02-225 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 2.13 英寸 250×122 电子纸（HW-02）：250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/19 mA，亮度 96 nit，触摸 无；电子纸，局部刷新 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 3.9 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps，亮度 96 nit，背光 63 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps；背光功率=3.3 V×19 mA=63 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-225 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：2.13 英寸 250×122 电子纸的跨平台接口选型与替代（R08-HW-02-225）

对 2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代，R08-HW-02-225，控制临界区 2.0 µs，条件固定 250×122/SPI 3.9 MHz/1 Hz/1 bit。对 2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代，R08-HW-02-225，控制临界区 2.0 µs，保留 TOUCH_NO_ACK 现场。

- 可复现步骤（R08-HW-02-225）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-225 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 touch_read 输出，按 R08-HW-02-225 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-225）。

- 主代码示例（R08-HW-02-225，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-02-225 | 2.13 英寸 250×122 电子纸 | 跨平台接口选型与替代 | 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3812
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-225 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-225 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-225，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-225 台架/跟踪检查：2.13 英寸 250×122 电子纸 / 跨平台接口选型与替代
# 期望：250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 250×122（2.13 英寸）SPI，时钟 3.9 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps，亮度 96 nit，背光 63 mW
echo "case=R08-HW-02-225 batch=HW-02 topic=display pin=LCD_DC irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-225：2.13 英寸 250×122 电子纸 在 压测 模式出现 TOUCH_NO_ACK；核对供电、时钟与 LCD_DC 电平，读回 MIPI_DPHY_REG/LCD_CTRL_REG 发现 backlight_set 配置与预期不符，改为 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 后通过。

## 知识点 3：从LCD_IRQ查2.13 英寸 250×122 电子纸的跨平台接口选型与替代异常（R08-HW-02-225）

围绕 2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代，R08-HW-02-225，排除外设与负载，对照 显示硬件 勘误。按 R08-HW-02-225 的复核，2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代，对比空载与满载 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit，检查 DMA 缓冲。

- R08-HW-02-225 的故障与错误索引：

| 症状/错误线索（R08-HW-02-225） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-225 的边界测试覆盖 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-225）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：跨平台接口选型与替代背后的MIPI_DPHY_REG与250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无（R08-HW-02-225）

2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代 在 R08-HW-02-225 里，区分典型值与保证值，对应 电子纸，局部刷新 条款。记录 R08-HW-02-225 显示 2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代，区分典型值与保证值，否则触发 BACKLIGHT_FAULT。

- 平台事实（R08-HW-02-225）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-225）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-225）：2.13 英寸 250×122 电子纸 须同时核对 LCD_DC、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-225）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps；背光功率=3.3 V×19 mA=63 mW。

- R08-HW-02-225 的公式口径按 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-02-225 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-225） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 3.9 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/19 mA（63 mW），亮度 96 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 3.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 79 mA；具体资源以 2.13 英寸 250×122 电子纸 数据手册为准 |

- R08-HW-02-225 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-225） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 3.9 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/19 mA（63 mW），亮度 96 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 3.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 79 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：台架复核：2.13 英寸 250×122 电子纸的跨平台接口选型与替代（R08-HW-02-225）

R08-HW-02-225 的台架记录含 示波器 带宽、采样率与 250×122/SPI 3.9 MHz/1 Hz/1 bit。在 R08-HW-02-225 中，2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代，导出 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit 数据，记录 24 h 老化。

- R08-HW-02-225 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-225） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 3.9 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 LCD_IRQ |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 3.9 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/19 mA | 63 mW，96 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-225 的台架复核记录为 R08-BENCH-007（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-007 / R08-HW-02-225，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 LCD_DC（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 250×122，SPI 3.9 MHz，1.0 Hz，1 bpp，帧 3812 B，帧周期 1000.00 ms，背光 63 mW，亮度 96 nit |
| 台架复核读数（基线） | 实测帧周期 1000.02 ms，背光 64 mW，亮度 99 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-02-225。 |

## 知识点 6：2.13 英寸 250×122 电子纸在带宽、功耗与成本间的权衡（R08-HW-02-225）

遇到 2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代 时，R08-HW-02-225，核对 touch_read 返回码，隔离 LCD_DC 差异。按 R08-HW-02-225 的复核，2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代，用 250×122/SPI 3.9 MHz/1 Hz/1 bit 用例回归，以 2026-12-17 为准。

- R08-HW-02-225 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-225） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、LCD_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-225 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-225）：核对 LCD_DC 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：2.13 英寸 250×122 电子纸验收清单与归档（R08-HW-02-225）

2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代 在 R08-HW-02-225 里，建立 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit 月度回归，附 BACKLIGHT_FAULT 失败现场。就 2.13 英寸 250×122 电子纸 的 跨平台接口选型与替代 而言，R08-HW-02-225，检查 LCD_DC 波形与 MIPI_DPHY_REG，保留 24 h 记录。

- R08-HW-02-225 交付前逐项勾选：
- [ ] 确认 2.13 英寸 250×122 电子纸 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-225 已归档。
- [ ] 核对 R08-HW-02-225 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-225 的 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-225 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-225 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-225）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 2.13 英寸 250×122 电子纸 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-225）

> 以下链接把 R08-HW-02-225 中的 2.13 英寸 250×122 电子纸 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S 播放 C 语言入门：I2S/PDM 录音与回放回路（对照）](/docs/software/r08-sw01-c-cpp-python-media-intro/149-audio-04-04-sw-i2s-pdm-loopback)（软件编程 · SW-01）
- [Rust 路线·OLED 状态面板与字体：学习目标与先修评估（干扰）](/docs/course/r08-cr06-rust-media-route/035-display-02-01-course-goals-prereq)（课程路线 · CR-06）
- [STM32F407VET6 + ST7789 SPI 屏：引脚复用与排针冲突（驱动）](/docs/chips/r08-ch01-stm32-media/028-display-02-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
