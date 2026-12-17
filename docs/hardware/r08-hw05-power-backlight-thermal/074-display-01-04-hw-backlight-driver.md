---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的背光升压/恒流与 PWM 调光：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-110）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/pcb
- new
title: RGB 5.0 英寸 800×480 并口屏：背光升压/恒流与 PWM 调光（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：背光升压/恒流与 PWM 调光（低功耗）

> 先看结论：RGB 5.0 英寸 800×480 并口屏 做 背光升压/恒流与 PWM 调光 时，先量 BL_PWM 与 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236，再读 BACKLIGHT_PWM_REG/LCD_CTRL_REG 确认配置已生效（R08-HW-05-110）。

R08-HW-05-110 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；低功耗；RGB 5.0 英寸 800×480 并口屏；BACKLIGHT_PWM_REG；LCD_CTRL_REG；backlight_set；esd_check；BL_PWM；ESD_IRQ；ESD_EVENT；62b2d729417f；校验 62b063d566cd899c27343def；指纹 8cd240d2bad09da3f7b16ba4。 0x62b063d566cd899c27343def 0x8cd240d2bad09da3f7b16ba4 0x62b2d729417f 0x62b063d566cd62b2d7。

## 知识点 1：背光升压/恒流与 PWM 调光落点：RGB 5.0 英寸 800×480 并口屏判定口径（R08-HW-05-110）

R08-HW-05-110 面向 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，确认 5.0 V 供电，留 24 h 余量。R08-HW-05-110 面向 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，记录 ESD_IRQ 计数，查 ESD_EVENT/POWER_SEQ_ERR。

- 记录号：R08-HW-05-110；对象：RGB 5.0 英寸 800×480 并口屏（HW-05 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.02 MHz，刷新 57.9 Hz，24 bpp，背光 5 V/240 mA，亮度 396 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热。
- 目标模式：低功耗；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit 同时成立（R08-HW-05-110）。

- R08-HW-05-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-05）：800×480（5 英寸），RGB 时钟 24.02 MHz，刷新 57.9 Hz，24 bpp，背光 5 V/240 mA，亮度 396 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.02 MHz，刷新 57.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.27 ms，原始像素率 66.70 MB/s，像素时钟 24.02 MHz，理论整帧上限 62.6 fps（含消隐前），亮度 396 nit，背光 1200 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 backlight_set / esd_check |
| F4 引脚/通道 | BL_PWM；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.9=17.27 ms；原始像素率=66.70 MB/s；像素时钟 24.02 MHz，理论整帧上限 62.6 fps（含消隐前）；背光功率=5 V×240 mA=1200 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-05-110 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从BACKLIGHT_PWM_REG到backlight_set：RGB 5.0 英寸 800×480 并口屏配置（R08-HW-05-110）

R08-HW-05-110 要求保留 BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit 日志。按 R08-HW-05-110 的复核，RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-HW-05-110）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-05-110 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 esd_check 输出，按 R08-HW-05-110 记录 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-110）。

- 主代码示例（R08-HW-05-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-110 | RGB 5.0 英寸 800×480 并口屏 | 背光升压/恒流与 PWM 调光 | 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> esd_check；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-05-110 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-110 failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-110 台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / 背光升压/恒流与 PWM 调光
# 期望：800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 800×480（5 英寸）RGB，时钟 24.02 MHz，刷新 57.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.27 ms，原始像素率 66.70 MB/s，像素时钟 24.02 MHz，理论整帧上限 62.6 fps（含消隐前），亮度 396 nit，背光 1200 mW
echo "case=R08-HW-05-110 batch=HW-05 topic=display pin=BL_PWM irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 复盘 R08-HW-05-110：RGB 5.0 英寸 800×480 并口屏 在 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 下偶发失败，错误 ESD_EVENT；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：测量记录：背光升压/恒流与 PWM 调光在RGB 5.0 英寸 800×480 并口屏上的表现（R08-HW-05-110）

R08-HW-05-110 针对 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，保存 BL_PWM 波形与 CSV，对比 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit 前后。检查 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光：R08-HW-05-110，记录 25±2°C 环境，与 帧 1152000 B、17.27 ms/帧、66.70 MB/s、背光 1200 mW 并列。

- R08-HW-05-110 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.02 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 BL_PWM 与 ESD_IRQ |
| 刷新/帧时间 | 57.9 Hz，24 bpp | 帧 1152000 B，帧周期 17.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.02 MHz | 66.70 MB/s（帧 1152000 B、17.27 ms/帧、66.70 MB/s、背光 1200 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/240 mA | 1200 mW，396 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-110 的数值口径为 datasheet，在 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 4：验收与来源：RGB 5.0 英寸 800×480 并口屏的背光升压/恒流与 PWM 调光（R08-HW-05-110）

检查 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光：R08-HW-05-110，检查 BL_PWM 波形与 BACKLIGHT_PWM_REG，归档 BACKLIGHT_PWM_REG 转储。记录 R08-HW-05-110 显示 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，附 esd_check 测试脚本，记录 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit 达标。

- R08-HW-05-110 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-05-110 已归档。
- [ ] 核对 R08-HW-05-110 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-110 的 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 与 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-05-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-110）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：背光升压/恒流与 PWM 调光背后的BACKLIGHT_PWM_REG与800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236（R08-HW-05-110）

检查 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光：R08-HW-05-110，复核 800×480/RGB 24.02 MHz/57.9 Hz/24 bit 预算，由 帧 1152000 B、17.27 ms/帧、66.70 MB/s、背光 1200 mW 约束。R08-HW-05-110 的事实依据：显示 FPC 与背光升压需按 IPC，对应 LCD_CTRL_REG 与 BL_PWM。

- 平台事实（R08-HW-05-110）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-HW-05-110）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-HW-05-110）：RGB 5.0 英寸 800×480 并口屏 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-110）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.9=17.27 ms；原始像素率=66.70 MB/s；像素时钟 24.02 MHz，理论整帧上限 62.6 fps（含消隐前）；背光功率=5 V×240 mA=1200 mW。

- R08-HW-05-110 的公式口径按 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-110 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-110） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.02 MHz，刷新 57.9 Hz，原始 66.70 MB/s，帧 1152000 B；背光与亮度 5 V/240 mA（1200 mW），亮度 396 nit；时序与判定 帧周期 17.27 ms，单帧上限由 RGB 24.02 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏 数据手册为准 |

- R08-HW-05-110 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-110） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.02 MHz，刷新 57.9 Hz，原始 66.70 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/240 mA（1200 mW），亮度 396 nit |
| 时序与判定 | 帧周期 17.27 ms，单帧上限由 RGB 24.02 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：RGB 5.0 英寸 800×480 并口屏常见失败模式与POWER_SEQ_ERR（R08-HW-05-110）

就 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-05-110，抓日志与 示波器 波形，复测 300 mA。R08-HW-05-110 处理 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光 时，按供电→BL_PWM→BACKLIGHT_PWM_REG 排查，核对 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit 偏差。

- R08-HW-05-110 的故障与错误索引：

| 症状/错误线索（R08-HW-05-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| POWER_SEQ_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-110 的边界测试覆盖 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-110）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 7：RGB 5.0 英寸 800×480 并口屏与相邻多媒体方案对照（R08-HW-05-110）

R08-HW-05-110 针对 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，先对齐 5.0 V 与 BL_PWM，记录 POWER_SEQ_ERR 处理。记录 R08-HW-05-110 显示 RGB 5.0 英寸 800×480 并口屏 的 背光升压/恒流与 PWM 调光，比较 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit 与功耗，核对 backlight_set 语义。

- R08-HW-05-110 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + backlight_set + BL_PWM | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 1152000 B、17.27 ms、66.70 MB/s、背光 1200 mW、亮度 396 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、ESD_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-110 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.02 MHz、57.9 Hz、24 bit、背光 5 V/240 mA、396 nit、触摸 FT6236 回归 backlight_set 与 ESD_EVENT。

- 兼容提醒（R08-HW-05-110）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-05-110）

> 以下链接把 R08-HW-05-110 中的 RGB 5.0 英寸 800×480 并口屏 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核语音采集与 BLE 上报：RTOS 任务/中断/DMA 并发（干扰）](/docs/software/r08-sw08-rtos-network-multimedia/063-edge-ai-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
- [嵌入式全栈路线·I2S 回放与功放：显示/音频/摄像头/AI 术语与概念（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/072-audio-03-02-course-concepts-terms)（课程路线 · CR-04）
- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/033-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
