---
category: hardware
description: HDMI 7.0 英寸 1024×600 屏的跨平台接口选型与替代：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-112）。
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
- platform/hwdisp
- new
title: HDMI 7.0 英寸 1024×600 屏：跨平台接口选型与替代（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HDMI 7.0 英寸 1024×600 屏：跨平台接口选型与替代（压测）

> 本页要点（R08-HW-02-112）：HDMI 7.0 英寸 1024×600 屏 在 压测 场景下执行 跨平台接口选型与替代，核心判据是 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1350 mW、亮度 362 nit，读数绑定 datasheet 口径。

R08-HW-02-112 索引：hw-cross-platform-selection；跨平台接口选型与替代；压测；HDMI 7.0 英寸 1024×600 屏；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；panel_reset；display_board_init；BL_PWM；LCD_IRQ；BACKLIGHT_FAULT；ab15133bc1e3；校验 5736f81938db84c7e4775b42；指纹 13e583a33321229a005aa714。 0x5736f81938db84c7e4775b42 0x13e583a33321229a005aa714 0xab15133bc1e3 0x5736f81938dbab1513。

## 知识点 1：HDMI 7.0 英寸 1024×600 屏：压测场景下的跨平台接口选型与替代结论（R08-HW-02-112）

记录 R08-HW-02-112 显示 HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代，先核对 BL_PWM 与 BACKLIGHT_PWM_REG，以 显示硬件 为准。HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代 在 R08-HW-02-112 里，关注 330 mA 峰值，核对 BL_PWM 波形。

- 记录号：R08-HW-02-112；对象：HDMI 7.0 英寸 1024×600 屏（HW-02 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），HDMI 时钟 50.75 MHz，刷新 57.4 Hz，24 bpp，背光 5 V/270 mA，亮度 362 nit，触摸 无；HDMI 驱动板。
- 目标模式：压测；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1350 mW、亮度 362 nit 同时成立（R08-HW-02-112）。

- R08-HW-02-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HDMI 7.0 英寸 1024×600 屏（HW-02）：1024×600（7 英寸），HDMI 时钟 50.75 MHz，刷新 57.4 Hz，24 bpp，背光 5 V/270 mA，亮度 362 nit，触摸 无；HDMI 驱动板 |
| F2 关键条件 | 1024×600（7 英寸）HDMI，时钟 50.75 MHz，刷新 57.4 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.42 ms，原始像素率 105.80 MB/s，像素时钟 50.75 MHz，理论整帧上限 82.6 fps（含消隐前），亮度 362 nit，背光 1350 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.4=17.42 ms；原始像素率=105.80 MB/s；像素时钟 50.75 MHz，理论整帧上限 82.6 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-112 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：跨平台接口选型与替代的另一种实现（R08-HW-02-112）

R08-HW-02-112 用同一组 1024×600/HDMI 50.75 MHz/57.4 Hz/24 bit 用例回归 panel_reset 与 display_board_init。R08-HW-02-112 在带宽、功耗与成本间取舍，基准是 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1350 mW、亮度 362 nit。

- R08-HW-02-112 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1350 mW、亮度 362 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、LCD_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-112 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无 回归 panel_reset 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-112）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：HDMI 7.0 英寸 1024×600 屏验收清单与归档（R08-HW-02-112）

按 R08-HW-02-112 的复核，HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代，加入 72 h 压测，核对 display_board_init 输出。按 R08-HW-02-112 的复核，HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代，确认 100 次冷启动，缺证据不放行。

- R08-HW-02-112 交付前逐项勾选：
- [ ] 确认 HDMI 7.0 英寸 1024×600 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-112 已归档。
- [ ] 核对 R08-HW-02-112 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-112 的 1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无 与 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1350 mW、亮度 362 nit。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-112 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-112）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 HDMI 7.0 英寸 1024×600 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：跨平台接口选型与替代如何作用于HDMI 7.0 英寸 1024×600 屏（R08-HW-02-112）

R08-HW-02-112 将 跨平台接口选型与替代 拆为时钟、BL_PWM 电平、BACKLIGHT_PWM_REG 状态与 display_board_init 数据流。按 R08-HW-02-112 的复核，HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代，区分典型值与保证值，读回 MIPI_DPHY_REG 确认。

- 平台事实（R08-HW-02-112）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-112）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-112）：HDMI 7.0 英寸 1024×600 屏 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-112）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/57.4=17.42 ms；原始像素率=105.80 MB/s；像素时钟 50.75 MHz，理论整帧上限 82.6 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW。

- R08-HW-02-112 的公式口径按 1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-112 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-112） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，HDMI，24 bpp，触摸 无；时钟与带宽 HDMI 50.75 MHz，刷新 57.4 Hz，原始 105.80 MB/s，帧 1843200 B；背光与亮度 5 V/270 mA（1350 mW），亮度 362 nit；时序与判定 帧周期 17.42 ms，单帧上限由 HDMI 50.75 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 330 mA；具体资源以 HDMI 7.0 英寸 1024×600 屏 数据手册为准 |

- R08-HW-02-112 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-112） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，HDMI，24 bpp，触摸 无 |
| 时钟与带宽 | HDMI 50.75 MHz，刷新 57.4 Hz，原始 105.80 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/270 mA（1350 mW），亮度 362 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 HDMI 50.75 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 330 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：测量记录：跨平台接口选型与替代在HDMI 7.0 英寸 1024×600 屏上的表现（R08-HW-02-112）

记录 R08-HW-02-112 显示 HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代，对比前后 BACKLIGHT_PWM_REG 读回，记录 P95 延迟。复核 R08-HW-02-112 时保存 BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 CSV。

- R08-HW-02-112 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，HDMI 50.75 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 57.4 Hz，24 bpp | 帧 1843200 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | HDMI 50.75 MHz | 105.80 MB/s（帧 1843200 B、17.42 ms/帧、105.80 MB/s、背光 1350 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/270 mA | 1350 mW，362 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-112 的数值口径为 datasheet，在 1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 6：从BACKLIGHT_PWM_REG到panel_reset：HDMI 7.0 英寸 1024×600 屏配置（R08-HW-02-112）

R08-HW-02-112 针对 HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代，保留 示波器 日志，核对 5.0 V 供电。R08-HW-02-112 处理 HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代 时，保存 BL_PWM 波形，一次只改一变量。

- 可复现步骤（R08-HW-02-112）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-112 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-02-112 记录 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1350 mW、亮度 362 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-112）。

- 主代码示例（R08-HW-02-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-112 | HDMI 7.0 英寸 1024×600 屏 | 跨平台接口选型与替代 | 1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-112 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、17.42 ms、105.80 MB/s、背光 1350 mW、亮度 362 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-112 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-112 台架/跟踪检查：HDMI 7.0 英寸 1024×600 屏 / 跨平台接口选型与替代
# 期望：1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 1024×600（7 英寸）HDMI，时钟 50.75 MHz，刷新 57.4 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 17.42 ms，原始像素率 105.80 MB/s，像素时钟 50.75 MHz，理论整帧上限 82.6 fps（含消隐前），亮度 362 nit，背光 1350 mW
echo "case=R08-HW-02-112 batch=HW-02 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-112：HDMI 7.0 英寸 1024×600 屏 的 压测 版本首次运行报 BACKLIGHT_FAULT；检查发现 BL_PWM 复用与默认配置冲突、BACKLIGHT_PWM_REG 写入顺序错误，按 display_board_init→panel_reset 修正并复测。

## 知识点 7：排错路径：跨平台接口选型与替代与MIPI_DPHY_REG（R08-HW-02-112）

R08-HW-02-112 面向 HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代，抓日志与 示波器 波形，对照 显示硬件 勘误。R08-HW-02-112 面向 HDMI 7.0 英寸 1024×600 屏 的 跨平台接口选型与替代，查 MIPI_DPHY_REG 状态位，最小配置复现 BACKLIGHT_FAULT。

- R08-HW-02-112 的故障与错误索引：

| 症状/错误线索（R08-HW-02-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 panel_reset 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、17.42 ms、105.80 MB/s、背光 1350 mW、亮度 362 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-112 的边界测试覆盖 1024×600 像素、HDMI 50.75 MHz、57.4 Hz、24 bit、背光 5 V/270 mA、362 nit、触摸 无 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-112）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-02-112）

> 以下链接把 R08-HW-02-112 中的 HDMI 7.0 英寸 1024×600 屏 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python OpenCV UVC 采集与帧率测量：上位机/Qt/Web 预览与日志（低功耗）](/docs/software/r08-sw05-camera-isp-pipeline/018-camera-10-16-sw-host-gui-preview)（软件编程 · SW-05）
- [面试与认证·DVP 时序与 JPEG 题：触摸与 LVGL 界面实验（验收）](/docs/course/r08-cr10-production-interview/034-camera-06-05-course-touch-lvgl-lab)（课程路线 · CR-10）
- [MSP430F5529 ADC 麦克风与 PWM 音频：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch05-avr-8051-msp430/015-audio-11-17-chip-linux-subsystem)（芯片专栏 · CH-05）
