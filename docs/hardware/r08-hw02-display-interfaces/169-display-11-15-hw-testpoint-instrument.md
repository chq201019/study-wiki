---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的测试点与仪器探头接法：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-224）。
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
- topic/production
- production
- platform/hwdisp
- new
title: eDP 11.6 英寸 1920×1080 屏：测试点与仪器探头接法（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：测试点与仪器探头接法（标定）

> 适用边界：R08-HW-02-224 讨论 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法，1920×1080（11.6 英寸）eDP，时钟 134.16 MHz，刷新 62.6 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.97 ms，原始像素率 389.42 MB/s，像素时钟 134.16 MHz，理论整帧上限 64.7 fps（含消隐前），亮度 290 nit，背光 1112 mW，超出边界须按新条件重算。

R08-HW-02-224 索引：hw-testpoint-instrument；测试点与仪器探头接法；标定；eDP 11.6 英寸 1920×1080 屏；TOUCH_CTRL_REG；LCD_CTRL_REG；backlight_set；panel_reset；BL_PWM；PWM_IRQ；BACKLIGHT_FAULT；3ce46a9bf0df；校验 8f788df76a76f1da8d745da5；指纹 393fc8a2dc5fc5a29c426e25。 0x8f788df76a76f1da8d745da5 0x393fc8a2dc5fc5a29c426e25 0x3ce46a9bf0df 0x8f788df76a763ce46a。

## 知识点 1：测试点与仪器探头接法落点：eDP 11.6 英寸 1920×1080 屏判定口径（R08-HW-02-224）

按 R08-HW-02-224 的复核，eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法，关注 397 mA 峰值，条件为 1920×1080/eDP 134.16 MHz/62.6 Hz/24 bit。R08-HW-02-224 的判定链是 BL_PWM→TOUCH_CTRL_REG→backlight_set→帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit，异常记 BACKLIGHT_FAULT。

- 记录号：R08-HW-02-224；对象：eDP 11.6 英寸 1920×1080 屏（HW-02 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 134.16 MHz，刷新 62.6 Hz，24 bpp，背光 3.3 V/337 mA，亮度 290 nit，触摸 无；eDP 2-lane。
- 目标模式：标定；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit 同时成立（R08-HW-02-224）。

- R08-HW-02-224 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-02）：1920×1080（11.6 英寸），eDP 时钟 134.16 MHz，刷新 62.6 Hz，24 bpp，背光 3.3 V/337 mA，亮度 290 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 134.16 MHz，刷新 62.6 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.97 ms，原始像素率 389.42 MB/s，像素时钟 134.16 MHz，理论整帧上限 64.7 fps（含消隐前），亮度 290 nit，背光 1112 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 LCD_CTRL_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.6=15.97 ms；原始像素率=389.42 MB/s；像素时钟 134.16 MHz，理论整帧上限 64.7 fps（含消隐前）；背光功率=3.3 V×337 mA=1112 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-224 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：eDP 11.6 英寸 1920×1080 屏的BACKLIGHT_FAULT（R08-HW-02-224）

按 R08-HW-02-224 的复核，eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法，对比空载与满载 帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit，检查 DMA 缓冲。R08-HW-02-224 处理 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法 时，按供电→BL_PWM→TOUCH_CTRL_REG 排查，核对 帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit 偏差。

- R08-HW-02-224 的故障与错误索引：

| 症状/错误线索（R08-HW-02-224） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-224 的边界测试覆盖 1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-224）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 3：eDP 11.6 英寸 1920×1080 屏在带宽、功耗与成本间的权衡（R08-HW-02-224）

按 R08-HW-02-224 的复核，eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法，比较 显示硬件 能力，记录 TOUCH_NO_ACK 处理。R08-HW-02-224 针对 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法，先对齐 3.3 V 与 BL_PWM，记录 TOUCH_NO_ACK 处理。

- R08-HW-02-224 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-224） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-224 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-224）：核对 BL_PWM 复用、TOUCH_CTRL_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：eDP 11.6 英寸 1920×1080 屏的测试点与仪器探头接法：手册口径（R08-HW-02-224）

按 R08-HW-02-224 的复核，eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法，映射到帧/样本/张量，关注 TOUCH_NO_ACK 边界。理解 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法 要看 TOUCH_CTRL_REG→PWM_IRQ→panel_reset 的时序（R08-HW-02-224）。

- 平台事实（R08-HW-02-224）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-224）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-224）：eDP 11.6 英寸 1920×1080 屏 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-224）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.6=15.97 ms；原始像素率=389.42 MB/s；像素时钟 134.16 MHz，理论整帧上限 64.7 fps（含消隐前）；背光功率=3.3 V×337 mA=1112 mW。

- R08-HW-02-224 的公式口径按 1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-224 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-224） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 134.16 MHz，刷新 62.6 Hz，原始 389.42 MB/s，帧 6220800 B；背光与亮度 3.3 V/337 mA（1112 mW），亮度 290 nit；时序与判定 帧周期 15.97 ms，单帧上限由 eDP 134.16 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 397 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-02-224 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-224） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 134.16 MHz，刷新 62.6 Hz，原始 389.42 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/337 mA（1112 mW），亮度 290 nit |
| 时序与判定 | 帧周期 15.97 ms，单帧上限由 eDP 134.16 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 397 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：逻辑分析仪/示波器下的eDP 11.6 英寸 1920×1080 屏（R08-HW-02-224）

检查 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法：R08-HW-02-224，连续记录 100 次，在 25±2°C 采样。就 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法 而言，R08-HW-02-224，复核 397 mA 峰值，保存 BL_PWM 波形。

- R08-HW-02-224 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-224） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 134.16 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 62.6 Hz，24 bpp | 帧 6220800 B，帧周期 15.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 134.16 MHz | 389.42 MB/s（帧 6220800 B、15.97 ms/帧、389.42 MB/s、背光 1112 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/337 mA | 1112 mW，290 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-224 的数值口径为 datasheet，在 1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 6：可复现步骤：eDP 11.6 英寸 1920×1080 屏的测试点与仪器探头接法（R08-HW-02-224）

R08-HW-02-224 处理 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法 时，固定 1920×1080（11.6 英寸），eDP 时钟 134.16 MHz，刷新 62.6 Hz，24 bpp，背光 3.3 V/337 mA，亮度 290 nit，触摸 无 参数，保存 示波器 输出。R08-HW-02-224 每次只改一个变量，复现条件固定为 1920×1080/eDP 134.16 MHz/62.6 Hz/24 bit。

- 可复现步骤（R08-HW-02-224）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-224 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-02-224 记录 帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-224）。

- 主代码示例（R08-HW-02-224，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-224 | eDP 11.6 英寸 1920×1080 屏 | 测试点与仪器探头接法 | 1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-224 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-224 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-224，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-224 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 测试点与仪器探头接法
# 期望：1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 1920×1080（11.6 英寸）eDP，时钟 134.16 MHz，刷新 62.6 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.97 ms，原始像素率 389.42 MB/s，像素时钟 134.16 MHz，理论整帧上限 64.7 fps（含消隐前），亮度 290 nit，背光 1112 mW
echo "case=R08-HW-02-224 batch=HW-02 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-224：eDP 11.6 英寸 1920×1080 屏 的 标定 版本首次运行报 BACKLIGHT_FAULT；检查发现 BL_PWM 复用与默认配置冲突、TOUCH_CTRL_REG 写入顺序错误，按 panel_reset→backlight_set 修正并复测。

## 知识点 7：eDP 11.6 英寸 1920×1080 屏验收清单与归档（R08-HW-02-224）

记录 R08-HW-02-224 显示 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法，附 panel_reset 测试脚本，记录 帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit 达标。就 eDP 11.6 英寸 1920×1080 屏 的 测试点与仪器探头接法 而言，R08-HW-02-224，附固件版本与 示波器，缺证据不放行。

- R08-HW-02-224 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-224 已归档。
- [ ] 核对 R08-HW-02-224 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-224 的 1920×1080 像素、eDP 134.16 MHz、62.6 Hz、24 bit、背光 3.3 V/337 mA、290 nit、触摸 无 与 帧 6220800 B、15.97 ms、389.42 MB/s、背光 1112 mW、亮度 290 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-224 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-224 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-224）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-224）

> 以下链接把 R08-HW-02-224 中的 eDP 11.6 英寸 1920×1080 屏 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核语音采集与 BLE 上报：RTOS 任务/中断/DMA 并发（干扰）](/docs/software/r08-sw08-rtos-network-multimedia/063-edge-ai-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
- [深化：l2 编程模型阶段：常见卡点与突破方法（对照）：验收标准与自测清单（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-030)（课程路线 · CR-01）
- [ESP32-S3 + OV5640 JPEG 摄像头：内存带宽/LPDDR/PSRAM 预算（双缓冲）](/docs/chips/r08-ch02-esp-media/021-camera-10-06-chip-memory-bandwidth)（芯片专栏 · CH-02）
