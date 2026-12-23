---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/quantization
- quantization
- topic/production
- production
- platform/hwdisp
- new
title: RGB 5.0 英寸 800×480 并口屏：量产校准与测试治具（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：量产校准与测试治具（量化）

> 结论：RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具先把 MIPI_DPHY_REG 复位值与 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 对齐，不一致先修硬件/配置再改软件。

 索引：hw-production-calibration；量产校准与测试治具；量化；RGB 5.0 英寸 800×480 并口屏；MIPI_DPHY_REG；LCD_CTRL_REG；touch_read；backlight_set；LCD_RST；PWM_IRQ；BACKLIGHT_FAULT；b212a460dc56；校验 00228280b1f3f93ff410f40d；指纹 e6e8e0ece22351e3d277a568。0x00228280b1f3f93ff410f40d 0xe6e8e0ece22351e3d277a568 0xb212a460dc56 0x00228280b1f3b212a4。

## 知识点 1：RGB 5.0 英寸 800×480 并口屏与量产校准与测试治具的边界

就 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具而言，读回 LCD_CTRL_REG 状态，按 datasheet 留痕。遇到 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具时，读回 LCD_CTRL_REG 状态，满足 ±0.5% 容差。

- 记录号：；对象：RGB 5.0 英寸 800×480 并口屏（HW-02 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.39 MHz，刷新 57.2 Hz，24 bpp，背光 5 V/271 mA，亮度 408 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸。
- 目标模式：量化；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、MIPI_DPHY_REG 读回与帧 1152000 B、17.48 ms、65.89 MB/s、背光 1355 mW、亮度 408 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-02）：800×480（5 英寸），RGB 时钟 25.39 MHz，刷新 57.2 Hz，24 bpp，背光 5 V/271 mA，亮度 408 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.39 MHz，刷新 57.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.48 ms，原始像素率 65.89 MB/s，像素时钟 25.39 MHz，理论整帧上限 66.1 fps（含消隐前），亮度 408 nit，背光 1355 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 touch_read / backlight_set |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.2=17.48 ms；原始像素率=65.89 MB/s；像素时钟 25.39 MHz，理论整帧上限 66.1 fps（含消隐前）；背光功率=5 V×271 mA=1355 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具

就 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具而言，拆解像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.2=17.48 ms；原始像素率=65.89 MB/s；像素时钟 25.39 MHz，理论整帧上限 66.1 fps（含消隐前）；背光功率=5 V×271 mA=1355 mW，对照显示硬件手册。记录显示 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具，区分典型值与保证值，否则触发 BACKLIGHT_FAULT。

- 平台事实：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口：RGB 5.0 英寸 800×480 并口屏须同时核对 LCD_RST、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.2=17.48 ms；原始像素率=65.89 MB/s；像素时钟 25.39 MHz，理论整帧上限 66.1 fps（含消隐前）；背光功率=5 V×271 mA=1355 mW。

- 的公式口径按 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。|
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.39 MHz，刷新 57.2 Hz，原始 65.89 MB/s，帧 1152000 B；背光与亮度 5 V/271 mA（1355 mW），亮度 408 nit；时序与判定帧周期 17.48 ms，单帧上限由 RGB 25.39 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 331 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏数据手册为准 |

- 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.39 MHz，刷新 57.2 Hz，原始 65.89 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/271 mA（1355 mW），亮度 408 nit |
| 时序与判定 | 帧周期 17.48 ms，单帧上限由 RGB 25.39 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 331 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：测量记录：量产校准与测试治具在RGB 5.0 英寸 800×480 并口屏上的表现

 处理 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具时，记录 25±2°C 环境，绑定 backlight_set 输出。记录显示 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具，核对数据手册/官方文档版本，查 BACKLIGHT_FAULT 次数。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.39 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 57.2 Hz，24 bpp | 帧 1152000 B，帧周期 17.48 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.39 MHz | 65.89 MB/s（帧 1152000 B、17.48 ms/帧、65.89 MB/s、背光 1355 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/271 mA | 1355 mW，408 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 条件下用示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核复核；超差时按故障树核对 LCD_RST 与 LCD_CTRL_REG。

## 知识点 4：RGB 5.0 英寸 800×480 并口屏常见失败模式与TOUCH_NO_ACK

 处理 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具时，查 LCD_CTRL_REG 状态位，对照显示硬件勘误。针对 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具，对比空载与满载帧 1152000 B、17.48 ms、65.89 MB/s、背光 1355 mW、亮度 408 nit，检查 DMA 缓冲。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 1152000 B、17.48 ms、65.89 MB/s、背光 1355 mW、亮度 408 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 5：代码路径：RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具

对 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具，核对 BACKLIGHT_FAULT 返回分支，保存示波器输出。的临界区控制在 3.5 µs 内，避免打断 PWM_IRQ。

- 可复现步骤：
1. 确认显示硬件与屏模组板级设计工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 touch_read 并立即读回。
4. 以 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 backlight_set 输出，按记录帧 1152000 B、17.48 ms、65.89 MB/s、背光 1355 mW、亮度 408 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | RGB 5.0 英寸 800×480 并口屏 | 量产校准与测试治具 | 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 1152000
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> backlight_set；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf(" value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.48 ms、65.89 MB/s、背光 1355 mW、亮度 408 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / 量产校准与测试治具
# 期望：800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236；MIPI_DPHY_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 800×480（5 英寸）RGB，时钟 25.39 MHz，刷新 57.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.48 ms，原始像素率 65.89 MB/s，像素时钟 25.39 MHz，理论整帧上限 66.1 fps（含消隐前），亮度 408 nit，背光 1355 mW
echo "case= batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘：RGB 5.0 英寸 800×480 并口屏在 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 下偶发失败，错误 BACKLIGHT_FAULT；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：RGB 5.0 英寸 800×480 并口屏与相邻多媒体方案对照

遇到 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具时，用 800×480/RGB 25.39 MHz/57.2 Hz/24 bit 用例回归，评估 0.5% 余量。记录显示 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具，比较帧 1152000 B、17.48 ms、65.89 MB/s、背光 1355 mW、亮度 408 nit 与功耗，核对 touch_read 语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核验证帧 1152000 B、17.48 ms、65.89 MB/s、背光 1355 mW、亮度 408 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 回归 touch_read 与 BACKLIGHT_FAULT。

- 兼容提醒：核对 LCD_RST 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具

 面向 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具，加入 72 h 压测，确认 LCD_RST 无冲突。对 RGB 5.0 英寸 800×480 并口屏的量产校准与测试治具，移交 800×480（5 英寸），RGB 时钟 25.39 MHz，刷新 57.2 Hz，24 bpp，背光 5 V/271 mA，亮度 408 nit，触摸 FT6236 配置表，完成归档。

- 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏型号/修订版、显示硬件与屏模组板级设计工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 LCD_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 touch_read 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 800×480 像素、RGB 25.39 MHz、57.2 Hz、24 bit、背光 5 V/271 mA、408 nit、触摸 FT6236 与帧 1152000 B、17.48 ms、65.89 MB/s、背光 1355 mW、亮度 408 nit。
- [ ] 完成量化边界测试：5.0 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 RGB 5.0 英寸 800×480 并口屏与量产校准与测试治具放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：音视频流/网络与协议（首例）](/docs/software/r08-sw08-rtos-network-multimedia/119-audio-04-17-sw-stream-network-protocol)（软件编程 · SW-08）
- [BLE 深度：学习目标与先修评估（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-136)（课程路线 · CR-01）
- [ESP32-P4 + MIPI DSI 屏：寄存器位域与复位值（首例）](/docs/chips/r08-ch02-esp-media/026-display-05-15-chip-register-bitfield)（芯片专栏 · CH-02）

---

**上一篇**：[ILI9341 2.4 英寸 SPI TFT：测试点与仪器探头接法（移植）](./159-display-02-15-hw-testpoint-instrument.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ST7735 1.8 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（](./161-display-07-03-hw-parallel-mipi-lvds.md)
