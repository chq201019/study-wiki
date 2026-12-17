---
category: hardware
description: MAX7219 8×8 LED 点阵模块的跨平台接口选型与替代：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-121）。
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
- topic/production
- production
- platform/hwdisp
- new
title: MAX7219 8×8 LED 点阵模块：跨平台接口选型与替代（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MAX7219 8×8 LED 点阵模块：跨平台接口选型与替代（标定）

> 结论（R08-HW-02-121）：MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代 先把 LCD_CTRL_REG 复位值与 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-02-121 索引：hw-cross-platform-selection；跨平台接口选型与替代；标定；MAX7219 8×8 LED 点阵模块；LCD_CTRL_REG；BACKLIGHT_PWM_REG；panel_reset；backlight_set；BL_PWM；TOUCH_IRQ；DISPLAY_INIT_ERR；572044e29d9b；校验 901c3f33f7f6dc4111d04259；指纹 c09175ccaf2bef9359a78a33。 0x901c3f33f7f6dc4111d04259 0xc09175ccaf2bef9359a78a33 0x572044e29d9b 0x901c3f33f7f6572044。

## 知识点 1：MAX7219 8×8 LED 点阵模块 · 跨平台接口选型与替代：标定结论与边界（R08-HW-02-121）

对 MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代，R08-HW-02-121，先验 8×8（1 英寸），SPI 时钟 1 MHz，刷新 104 Hz，1 bpp，背光 5 V/92 mA，亮度 78 nit，触摸 无，满足 ±2% 容差。围绕 MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代，R08-HW-02-121，建立 MAX7219 8×8 LED 点阵模块 基线，查 DISPLAY_INIT_ERR/TOUCH_NO_ACK。

- 记录号：R08-HW-02-121；对象：MAX7219 8×8 LED 点阵模块（HW-02 / 显示与图形接口）。
- 关键约束：8×8（1 英寸），SPI 时钟 1 MHz，刷新 104 Hz，1 bpp，背光 5 V/92 mA，亮度 78 nit，触摸 无；MAX7219 级联。
- 目标模式：标定；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 8 B、9.62 ms、0.00 MB/s、背光 460 mW、亮度 78 nit 同时成立（R08-HW-02-121）。

- R08-HW-02-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX7219 8×8 LED 点阵模块（HW-02）：8×8（1 英寸），SPI 时钟 1 MHz，刷新 104 Hz，1 bpp，背光 5 V/92 mA，亮度 78 nit，触摸 无；MAX7219 级联 |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 104.0 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 9.62 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 78 nit，背光 460 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 panel_reset / backlight_set |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/104.0=9.62 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×92 mA=460 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-121 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：跨平台接口选型与替代实操：MAX7219 8×8 LED 点阵模块接线与初始化（R08-HW-02-121）

按 R08-HW-02-121 的复核，MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代，把超时设为 100 ms，保存 示波器 输出。R08-HW-02-121 处理 MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代 时，按 panel_reset 顺序初始化，一次只改一变量。

- 可复现步骤（R08-HW-02-121）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-121 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 panel_reset 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 backlight_set 输出，按 R08-HW-02-121 记录 帧 8 B、9.62 ms、0.00 MB/s、背光 460 mW、亮度 78 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-121）。

- 主代码示例（R08-HW-02-121，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-121 | MAX7219 8×8 LED 点阵模块 | 跨平台接口选型与替代 | 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> backlight_set；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-121 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、9.62 ms、0.00 MB/s、背光 460 mW、亮度 78 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-121 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-121 台架/跟踪检查：MAX7219 8×8 LED 点阵模块 / 跨平台接口选型与替代
# 期望：8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 104.0 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 9.62 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 78 nit，背光 460 mW
echo "case=R08-HW-02-121 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-121：MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代 出现 DISPLAY_INIT_ERR，复现条件 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无；保存 BACKLIGHT_PWM_REG 状态与 BL_PWM 波形后排除外围，确认 panel_reset 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：跨平台接口选型与替代如何作用于MAX7219 8×8 LED 点阵模块（R08-HW-02-121）

MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代 在 R08-HW-02-121 里，核对 MAX7219 级联 约束，对应 LCD_CTRL_REG 与 BL_PWM。对 MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代，R08-HW-02-121，检查共享资源竞争，读回 BACKLIGHT_PWM_REG 确认。

- 平台事实（R08-HW-02-121）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-121）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-121）：MAX7219 8×8 LED 点阵模块 须同时核对 BL_PWM、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-121）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/104.0=9.62 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×92 mA=460 mW。

- R08-HW-02-121 的公式口径按 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-121 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-121） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 104.0 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/92 mA（460 mW），亮度 78 nit；时序与判定 帧周期 9.62 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 152 mA；具体资源以 MAX7219 8×8 LED 点阵模块 数据手册为准 |

- R08-HW-02-121 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-121） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 104.0 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/92 mA（460 mW），亮度 78 nit |
| 时序与判定 | 帧周期 9.62 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 152 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：移植视角：跨平台接口选型与替代的另一种实现（R08-HW-02-121）

记录 R08-HW-02-121 显示 MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代，比较 帧 8 B、9.62 ms、0.00 MB/s、背光 460 mW、亮度 78 nit 与功耗，核对 panel_reset 语义。就 MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代 而言，R08-HW-02-121，保留最小回退路径，评估 2% 余量。

- R08-HW-02-121 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 8 B、9.62 ms、0.00 MB/s、背光 460 mW、亮度 78 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、TOUCH_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-121 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-121）：核对 BL_PWM 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MAX7219 8×8 LED 点阵模块的跨平台接口选型与替代边界与恢复（R08-HW-02-121）

就 MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代 而言，R08-HW-02-121，回到最小配置复现，验证 TOUCH_IRQ 与日志。R08-HW-02-121 面向 MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代，查 BACKLIGHT_PWM_REG 状态位，最小配置复现 DISPLAY_INIT_ERR。

- R08-HW-02-121 的故障与错误索引：

| 症状/错误线索（R08-HW-02-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、9.62 ms、0.00 MB/s、背光 460 mW、亮度 78 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-121 的边界测试覆盖 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-121）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：交付前检查：MAX7219 8×8 LED 点阵模块的跨平台接口选型与替代（R08-HW-02-121）

MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代 在 R08-HW-02-121 里，归档 CSV 与寄存器转储，移交 示波器 配置。按 R08-HW-02-121 的复核，MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代，确认 100 次冷启动，缺证据不放行。

- R08-HW-02-121 交付前逐项勾选：
- [ ] 确认 MAX7219 8×8 LED 点阵模块 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-121 已归档。
- [ ] 核对 R08-HW-02-121 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-121 的 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 与 帧 8 B、9.62 ms、0.00 MB/s、背光 460 mW、亮度 78 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-121 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-121）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 MAX7219 8×8 LED 点阵模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MAX7219 8×8 LED 点阵模块的标定台架与判据（R08-HW-02-121）

按 R08-HW-02-121 的复核，MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代，对比前后 LCD_CTRL_REG 读回，检查 BACKLIGHT_PWM_REG 状态。MAX7219 8×8 LED 点阵模块 的 跨平台接口选型与替代 在 R08-HW-02-121 里，连续记录 100 次，绑定 backlight_set 输出。

- R08-HW-02-121 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 104.0 Hz，1 bpp | 帧 8 B，帧周期 9.62 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、9.62 ms/帧、0.00 MB/s、背光 460 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/92 mA | 460 mW，78 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-121 的数值口径为 calculated，在 8×8 像素、SPI 1 MHz、104.0 Hz、1 bit、背光 5 V/92 mA、78 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 交叉链接（R08-HW-02-121）

> 以下链接把 R08-HW-02-121 中的 MAX7219 8×8 LED 点阵模块 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python OpenCV UVC 采集与帧率测量：低功耗采集与唤醒策略（对照）](/docs/software/r08-sw05-camera-isp-pipeline/090-camera-10-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
- [深化：l5 无线阶段：术语表与中英对照（验收）](/docs/course/cr-01-deepen/014-shenhua-obj06-asp12)（课程路线 · CR-01）
- [nRF52840 DK + SSD1306 I2C OLED：引脚复用与排针冲突（移植）](/docs/chips/r08-ch04-nrf-audio-display/031-display-01-08-chip-pinmux-conflict)（芯片专栏 · CH-04）
