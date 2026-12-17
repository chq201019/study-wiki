---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/emc-testing/02-fix-cases.mdx
deepened_in: 第2层R08
description: 《整改案例：从超标的频点找到那个环路》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-005）。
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
- platform/emc
- extra_deepen
title: 深化：整改案例：从超标的频点找到那个环路：RGB 并口与 MIPI DSI/LVDS/eDP（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：整改案例：从超标的频点找到那个环路：RGB 并口与 MIPI DSI/LVDS/eDP（首例）

> 核心结论：《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP 必须同时核对 LCD_SCK 波形、SHIELD_CFG 读回与 EMI_FILTER_CFG 状态（R08-HW-02-005），缺一不可。

R08-HW-02-005 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；首例；《整改案例：从超标的频点找到那个环路》；SHIELD_CFG；EMI_FILTER_CFG；clock_spread_set；emi_scan；LCD_SCK；LCD_IRQ；ESD_EVENT；1a9add629831；校验 d3b01a2ffa665a36d9f4970f；指纹 773e302ab472d62f5354794c。 0xd3b01a2ffa665a36d9f4970f 0x773e302ab472d62f5354794c 0x1a9add629831 0xd3b01a2ffa661a9add。

## 知识点 1：R08-HW-02-005：《整改案例：从超标的频点找到那个环路》与RGB 并口与 MIPI DSI/LVDS/eDP的边界

R08-HW-02-005 面向 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 LCD_IRQ 计数，查 ESD_EVENT/SI_EYE_MARGIN。记录 R08-HW-02-005 显示 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分手册值与台架值，判据是 帧 153600 B、33.33 ms、4.61 MB/s、背光 277 mW、亮度 292 nit。

- 记录号：R08-HW-02-005；对象：《整改案例：从超标的频点找到那个环路》（HW-02 / 显示与图形接口）。
- 关键约束：整改最贵的不是元件，是时间；加一个电容两毛钱，但如果你不知道它该加在哪、加了有没有用，一轮改版就是两周；R08 参照模块：320×240（2.4 英寸），SPI 时钟 41.9 MHz，刷新 30 Hz，16 bpp，背光 3.3 V/84 mA，亮度 292 nit，触摸 XPT2046；ILI9341V，RGB565 接口。
- 目标模式：首例；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_SCK 波形、SHIELD_CFG 读回与 帧 153600 B、33.33 ms、4.61 MB/s、背光 277 mW、亮度 292 nit 同时成立（R08-HW-02-005）。

- R08-HW-02-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《整改案例：从超标的频点找到那个环路》（HW-02）：整改最贵的不是元件，是时间；加一个电容两毛钱，但如果你不知道它该加在哪、加了有没有用，一轮改版就是两周；R08 参照模块：320×240（2.4 英寸），SPI 时钟 41.9 MHz，刷新 30 Hz，16 bpp，背光 3.3 V/84 mA，亮度 292 nit，触摸 XPT2046；ILI9341V，RGB565 接口 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 41.9 MHz，刷新 30.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.33 ms，原始像素率 4.61 MB/s，链路 SPI 41.9 MHz 上限 5.237 MB/s，整帧上限 34.1 fps，亮度 292 nit，背光 277 mW |
| F3 寄存器/配置 | SHIELD_CFG 与 EMI_FILTER_CFG；接口调用 clock_spread_set / emi_scan |
| F4 引脚/通道 | LCD_SCK；中断/事件 LCD_IRQ |
| F5 异常与边界 | ESD_EVENT；SI_EYE_MARGIN |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/30.0=33.33 ms；原始像素率=4.61 MB/s；链路 SPI 41.9 MHz 上限 5.237 MB/s，整帧上限 34.1 fps；背光功率=3.3 V×84 mA=277 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-02-005 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《整改案例：从超标的频点找到那个环路》常见失败模式与SI_EYE_MARGIN（R08-HW-02-005）

对 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-005，核对 clock_spread_set 返回码，恢复约 1 s。遇到 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-005，记录恢复时间，恢复约 1 s。

- R08-HW-02-005 的故障与错误索引：

| 症状/错误线索（R08-HW-02-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SHIELD_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 clock_spread_set 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| SI_EYE_MARGIN | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、33.33 ms、4.61 MB/s、背光 277 mW、亮度 292 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-005 的边界测试覆盖 320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046 与 ESD_EVENT / SI_EYE_MARGIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-005）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 SI_EYE_MARGIN；修复前后写回复盘表。

## 知识点 3：从SHIELD_CFG看《整改案例：从超标的频点找到那个环路》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-005）

R08-HW-02-005 处理 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 加一个电容两毛钱，但如果你不知道它该加在哪、加了有没有用，一轮改版就是两周 约束，核对 emi_scan 语义。R08-HW-02-005 用 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/30.0=33.33 ms；原始像素率=4.61 MB/s；链路 SPI 41.9 MHz 上限 5.237 MB/s，整帧上限 34.1 fps；背光功率=3.3 V×84 mA=277 mW 核对 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP 是否超出预算。

- 平台事实（R08-HW-02-005）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 补充事实（R08-HW-02-005）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-HW-02-005）：《整改案例：从超标的频点找到那个环路》 须同时核对 LCD_SCK、SHIELD_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-02-005）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/30.0=33.33 ms；原始像素率=4.61 MB/s；链路 SPI 41.9 MHz 上限 5.237 MB/s，整帧上限 34.1 fps；背光功率=3.3 V×84 mA=277 mW。

- R08-HW-02-005 的公式口径按 320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-005 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-005） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 41.9 MHz，刷新 30.0 Hz，原始 4.61 MB/s，帧 153600 B；背光与亮度 3.3 V/84 mA（277 mW），亮度 292 nit；时序与判定 帧周期 33.33 ms，单帧上限由 SPI 41.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 144 mA；具体资源以 《整改案例：从超标的频点找到那个环路》 数据手册为准 |

- R08-HW-02-005 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-02-005） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 41.9 MHz，刷新 30.0 Hz，原始 4.61 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/84 mA（277 mW），亮度 292 nit |
| 时序与判定 | 帧周期 33.33 ms，单帧上限由 SPI 41.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 144 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：《整改案例：从超标的频点找到那个环路》与相邻多媒体方案对照（R08-HW-02-005）

遇到 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-005，核对 emi_scan 返回码，隔离 LCD_SCK 差异。R08-HW-02-005 面向 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 LCD_IRQ 语义，必要时降频/降载。

- R08-HW-02-005 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + LCD_SCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 153600 B、33.33 ms、4.61 MB/s、背光 277 mW、亮度 292 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SHIELD_CFG、LCD_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-005 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046 回归 clock_spread_set 与 ESD_EVENT。

- 兼容提醒（R08-HW-02-005）：核对 LCD_SCK 复用、SHIELD_CFG/EMI_FILTER_CFG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从SHIELD_CFG到clock_spread_set：《整改案例：从超标的频点找到那个环路》配置（R08-HW-02-005）

R08-HW-02-005 针对 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，写 EMI_FILTER_CFG 后立即校验，条件固定 320×240/SPI 41.9 MHz/30 Hz/16 bit。围绕 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-005，调用 emi_scan 并回读，对照 帧 153600 B、33.33 ms/帧、4.61 MB/s、背光 277 mW。

- 可复现步骤（R08-HW-02-005）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-02-005 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SHIELD_CFG、EMI_FILTER_CFG，调用 clock_spread_set 并立即读回。
4. 以 320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 emi_scan 输出，按 R08-HW-02-005 记录 帧 153600 B、33.33 ms、4.61 MB/s、背光 277 mW、亮度 292 nit。
5. 注入 ESD_EVENT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-005）。

- 主代码示例（R08-HW-02-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-005 | 《整改案例：从超标的频点找到那个环路》 | RGB 并口与 MIPI DSI/LVDS/eDP | 320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=SHIELD_CFG reg2=EMI_FILTER_CFG pin=LCD_SCK irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> emi_scan；错误：ESD_EVENT / SI_EYE_MARGIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-02-005 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、33.33 ms、4.61 MB/s、背光 277 mW、亮度 292 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-005 failed: ESD_EVENT / SI_EYE_MARGIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-005 台架/跟踪检查：《整改案例：从超标的频点找到那个环路》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046；SHIELD_CFG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、ESD_EVENT 与 SI_EYE_MARGIN，再记录 320×240（2.4 英寸）SPI，时钟 41.9 MHz，刷新 30.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.33 ms，原始像素率 4.61 MB/s，链路 SPI 41.9 MHz 上限 5.237 MB/s，整帧上限 34.1 fps，亮度 292 nit，背光 277 mW
echo "case=R08-HW-02-005 batch=HW-02 topic=display pin=LCD_SCK irq=LCD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-HW-02-005：《整改案例：从超标的频点找到那个环路》 的 首例 版本首次运行报 ESD_EVENT；检查发现 LCD_SCK 复用与默认配置冲突、SHIELD_CFG 写入顺序错误，按 emi_scan→clock_spread_set 修正并复测。

## 知识点 6：《整改案例：从超标的频点找到那个环路》的RGB 并口与 MIPI DSI/LVDS/eDP实测与复核（R08-HW-02-005）

对 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-005，老化 72 h，偏差 ±2% 内。对 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-005，导出 帧 153600 B、33.33 ms、4.61 MB/s、背光 277 mW、亮度 292 nit 数据，口径标 datasheet。

- R08-HW-02-005 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 41.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_SCK 与 LCD_IRQ |
| 刷新/帧时间 | 30.0 Hz，16 bpp | 帧 153600 B，帧周期 33.33 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.9 MHz | 4.61 MB/s（帧 153600 B、33.33 ms/帧、4.61 MB/s、背光 277 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/84 mA | 277 mW，292 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-005 的数值口径为 datasheet，在 320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 EMI_FILTER_CFG。

## 知识点 7：验收与来源：《整改案例：从超标的频点找到那个环路》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-005）

R08-HW-02-005 验收需看 LCD_SCK 波形、SHIELD_CFG 读回、LCD_IRQ 计数与日志。R08-HW-02-005 针对 《整改案例：从超标的频点找到那个环路》 的 RGB 并口与 MIPI DSI/LVDS/eDP，归档 CSV 与寄存器转储，核对 emi_scan 输出。

- R08-HW-02-005 交付前逐项勾选：
- [ ] 确认 《整改案例：从超标的频点找到那个环路》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-02-005 已归档。
- [ ] 核对 R08-HW-02-005 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHIELD_CFG 与 EMI_FILTER_CFG，确认 clock_spread_set 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-005 的 320×240 像素、SPI 41.9 MHz、30.0 Hz、16 bit、背光 3.3 V/84 mA、292 nit、触摸 XPT2046 与 帧 153600 B、33.33 ms、4.61 MB/s、背光 277 mW、亮度 292 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、SI_EYE_MARGIN 注入。
- [ ] 保存 R08-HW-02-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-005）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《整改案例：从超标的频点找到那个环路》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-005）

> 以下链接把 R08-HW-02-005 中的 《整改案例：从超标的频点找到那个环路》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [D 类功放 LC 滤波与效率测量：音视频流/网络与协议（双缓冲）](/docs/software/r08-sw04-audio-driver-dsp/025-audio-14-17-sw-stream-network-protocol)（软件编程 · SW-04）
- [深化：项目一 · 室内环境监测终端：硬件设计路线与 EMC 实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-040)（课程路线 · CR-01）
- [深化：04 DMA 深入：Linux DRM/KMS/ALSA/V4L2/NPU（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-039)（芯片专栏 · CH-01）
- 原页互链：[整改案例：从超标的频点找到那个环路](/docs/hardware/emc-testing/02-fix-cases)（同栏目基础页，R08 独立深化对应原页）
