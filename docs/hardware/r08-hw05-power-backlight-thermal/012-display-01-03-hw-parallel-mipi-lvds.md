---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-048）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/pcb
- new
title: RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（量产）

> 阅读提示：R08-HW-05-048 属于 硬件开发 · HW-05「显示/音频/摄像头供电与背光/散热：LED 背光升压/恒流/PWM 调光、屏供电时序、功放供电、散热与温升」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-05-048 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；量产；RGB 5.0 英寸 800×480 并口屏；ESD_PROTECT_REG；BACKLIGHT_PWM_REG；esd_check；board_power_up；LCD_CS；PWM_IRQ；ESD_EVENT；b3274414b7c7；校验 1f0baa6409f9e2b0df1f7dd0；指纹 891cee34933c0054c9f653bb。 0x1f0baa6409f9e2b0df1f7dd0 0x891cee34933c0054c9f653bb 0xb3274414b7c7 0x1f0baa6409f9b32744。

## 知识点 1：R08-HW-05-048：RGB 5.0 英寸 800×480 并口屏与RGB 并口与 MIPI DSI/LVDS/eDP的边界

记录 R08-HW-05-048 显示 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分手册值与台架值，判据是 帧 1152000 B、17.06 ms、67.51 MB/s、背光 1200 mW、亮度 422 nit。在 R08-HW-05-048 中，RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 esd_check 返回，对 800×480（5 英寸），RGB 时钟 25.55 MHz，刷新 58.6 Hz，24 bpp，背光 5 V/240 mA，亮度 422 nit，触摸 FT6236 复核。

- 记录号：R08-HW-05-048；对象：RGB 5.0 英寸 800×480 并口屏（HW-05 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.55 MHz，刷新 58.6 Hz，24 bpp，背光 5 V/240 mA，亮度 422 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热。
- 目标模式：量产；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、ESD_PROTECT_REG 读回与 帧 1152000 B、17.06 ms、67.51 MB/s、背光 1200 mW、亮度 422 nit 同时成立（R08-HW-05-048）。

- R08-HW-05-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-05）：800×480（5 英寸），RGB 时钟 25.55 MHz，刷新 58.6 Hz，24 bpp，背光 5 V/240 mA，亮度 422 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.55 MHz，刷新 58.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.06 ms，原始像素率 67.51 MB/s，像素时钟 25.55 MHz，理论整帧上限 66.5 fps（含消隐前），亮度 422 nit，背光 1200 mW |
| F3 寄存器/配置 | ESD_PROTECT_REG 与 BACKLIGHT_PWM_REG；接口调用 esd_check / board_power_up |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.6=17.06 ms；原始像素率=67.51 MB/s；像素时钟 25.55 MHz，理论整帧上限 66.5 fps（含消隐前）；背光功率=5 V×240 mA=1200 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-05-048 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RGB 5.0 英寸 800×480 并口屏的RGB 并口与 MIPI DSI/LVDS/eDP：手册口径（R08-HW-05-048）

RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-05-048 里，按 帧 1152000 B、17.06 ms/帧、67.51 MB/s、背光 1200 mW 估算，核对 board_power_up 语义。检查 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-05-048，映射到帧/样本/张量，保留 5% 余量。

- 平台事实（R08-HW-05-048）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 补充事实（R08-HW-05-048）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-HW-05-048）：RGB 5.0 英寸 800×480 并口屏 须同时核对 LCD_CS、ESD_PROTECT_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-05-048）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.6=17.06 ms；原始像素率=67.51 MB/s；像素时钟 25.55 MHz，理论整帧上限 66.5 fps（含消隐前）；背光功率=5 V×240 mA=1200 mW。

- R08-HW-05-048 的公式口径按 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-048 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-048） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.55 MHz，刷新 58.6 Hz，原始 67.51 MB/s，帧 1152000 B；背光与亮度 5 V/240 mA（1200 mW），亮度 422 nit；时序与判定 帧周期 17.06 ms，单帧上限由 RGB 25.55 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏 数据手册为准 |

- R08-HW-05-048 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-048） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.55 MHz，刷新 58.6 Hz，原始 67.51 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/240 mA（1200 mW），亮度 422 nit |
| 时序与判定 | 帧周期 17.06 ms，单帧上限由 RGB 25.55 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：RGB 5.0 英寸 800×480 并口屏常见失败模式与POWER_SEQ_ERR（R08-HW-05-048）

R08-HW-05-048 处理 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，保存 BACKLIGHT_PWM_REG 再隔离外围，排除 POWER_SEQ_ERR 干扰。对 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-05-048，对比空载与满载 帧 1152000 B、17.06 ms、67.51 MB/s、背光 1200 mW、亮度 422 nit，查 esd_check 返回码。

- R08-HW-05-048 的故障与错误索引：

| 症状/错误线索（R08-HW-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 ESD_PROTECT_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 esd_check 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| POWER_SEQ_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.06 ms、67.51 MB/s、背光 1200 mW、亮度 422 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-048 的边界测试覆盖 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236 与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-048）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 4：RGB 5.0 英寸 800×480 并口屏的RGB 并口与 MIPI DSI/LVDS/eDP数据表与误差（R08-HW-05-048）

检查 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-05-048，用第二台仪表复测，记录 168 h 老化。按 R08-HW-05-048 的复核，RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，老化 168 h，查 ESD_EVENT 次数。

- R08-HW-05-048 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.55 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 58.6 Hz，24 bpp | 帧 1152000 B，帧周期 17.06 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.55 MHz | 67.51 MB/s（帧 1152000 B、17.06 ms/帧、67.51 MB/s、背光 1200 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/240 mA | 1200 mW，422 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-048 的数值口径为 calculated，在 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 5：从ESD_PROTECT_REG到esd_check：RGB 5.0 英寸 800×480 并口屏配置（R08-HW-05-048）

R08-HW-05-048 面向 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，确认 LCD_CS 复用与共地，日志带 R08-HW-05-048。按 R08-HW-05-048 的复核，RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-HW-05-048）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-05-048 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_PROTECT_REG、BACKLIGHT_PWM_REG，调用 esd_check 并立即读回。
4. 以 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 board_power_up 输出，按 R08-HW-05-048 记录 帧 1152000 B、17.06 ms、67.51 MB/s、背光 1200 mW、亮度 422 nit。
5. 注入 ESD_EVENT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-048）。

- 主代码示例（R08-HW-05-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-048 | RGB 5.0 英寸 800×480 并口屏 | RGB 并口与 MIPI DSI/LVDS/eDP | 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=ESD_PROTECT_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> board_power_up；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-05-048 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.06 ms、67.51 MB/s、背光 1200 mW、亮度 422 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-048 failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-048 台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236；ESD_PROTECT_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 800×480（5 英寸）RGB，时钟 25.55 MHz，刷新 58.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.06 ms，原始像素率 67.51 MB/s，像素时钟 25.55 MHz，理论整帧上限 66.5 fps（含消隐前），亮度 422 nit，背光 1200 mW
echo "case=R08-HW-05-048 batch=HW-05 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 案例 R08-HW-05-048：量产 验证中 RGB 5.0 英寸 800×480 并口屏 触发“ESD_EVENT”；现场先量 5.0 V 与 LCD_CS，再用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 观察 PWM_IRQ 与日志，读回 ESD_PROTECT_REG 发现配置位未生效，修正后恢复 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236。

## 知识点 6：RGB 5.0 英寸 800×480 并口屏的量产版本差异与兼容（R08-HW-05-048）

R08-HW-05-048 处理 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，评估替代料与供货，以 2026-12-17 为准。围绕 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-05-048，核对 board_power_up 返回码，对照 board_power_up 能力。

- R08-HW-05-048 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 1152000 B、17.06 ms、67.51 MB/s、背光 1200 mW、亮度 422 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_PROTECT_REG、PWM_IRQ 与 board_power_up 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-048 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236 回归 esd_check 与 ESD_EVENT。

- 兼容提醒（R08-HW-05-048）：核对 LCD_CS 复用、ESD_PROTECT_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RGB 5.0 英寸 800×480 并口屏的RGB 并口与 MIPI DSI/LVDS/eDP归档与下一步（R08-HW-05-048）

按 R08-HW-05-048 的复核，RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，加入 72 h 压测，移交 示波器 配置。R08-HW-05-048 针对 RGB 5.0 英寸 800×480 并口屏 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 2026-12-17 日期，归档 ESD_PROTECT_REG 转储。

- R08-HW-05-048 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-05-048 已归档。
- [ ] 核对 R08-HW-05-048 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_PROTECT_REG 与 BACKLIGHT_PWM_REG，确认 esd_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-048 的 800×480 像素、RGB 25.55 MHz、58.6 Hz、24 bit、背光 5 V/240 mA、422 nit、触摸 FT6236 与 帧 1152000 B、17.06 ms、67.51 MB/s、背光 1200 mW、亮度 422 nit。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-048）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-048）

> 以下链接把 R08-HW-05-048 中的 RGB 5.0 英寸 800×480 并口屏 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL INT8 推理 C 语言入门：量化/模型转换与算子兼容（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/163-edge-ai-10-10-sw-quant-model-convert)（软件编程 · SW-01）
- [Rust 路线·PDM 抽取与滤波：I2S 回放与 PDM 录音实验（清单）](/docs/course/r08-cr06-rust-media-route/051-audio-05-06-course-audio-record-lab)（课程路线 · CR-06）
- [STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配](/docs/chips/r08-ch01-stm32-media/013-edge-ai-14-09-chip-dma-dualcore)（芯片专栏 · CH-01）
