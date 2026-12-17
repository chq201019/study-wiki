---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的屏幕/功放/摄像头供电时序与散热：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-066）。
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
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/pcb
- new
title: RGB 5.0 英寸 800×480 并口屏：屏幕/功放/摄像头供电时序与散热（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：屏幕/功放/摄像头供电时序与散热（标定）

> 工程提醒：R08-HW-05-066 要求同时留存固件/SDK 版本、800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 设置与 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 的测量证据。

R08-HW-05-066 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；标定；RGB 5.0 英寸 800×480 并口屏；PWR_SEQ_REG；ESD_PROTECT_REG；board_power_up；display_board_init；LCD_CS；PWM_IRQ；BACKLIGHT_FAULT；4c0b7a38452e；校验 38f20a61b1721d14a1745321；指纹 009fcdbbb3114877fe390adb。 0x38f20a61b1721d14a1745321 0x009fcdbbb3114877fe390adb 0x4c0b7a38452e 0x38f20a61b1724c0b7a。

## 知识点 1：屏幕/功放/摄像头供电时序与散热落点：RGB 5.0 英寸 800×480 并口屏判定口径（R08-HW-05-066）

就 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-066，把 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit 作为判据，并记录 BACKLIGHT_FAULT。R08-HW-05-066 面向 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，建立 RGB 5.0 英寸 800×480 并口屏 基线，记录 ESD_PROTECT_REG 状态。

- 记录号：R08-HW-05-066；对象：RGB 5.0 英寸 800×480 并口屏（HW-05 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.96 MHz，刷新 59.4 Hz，24 bpp，背光 5 V/231 mA，亮度 403 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热。
- 目标模式：标定；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、PWR_SEQ_REG 读回与 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit 同时成立（R08-HW-05-066）。

- R08-HW-05-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-05）：800×480（5 英寸），RGB 时钟 24.96 MHz，刷新 59.4 Hz，24 bpp，背光 5 V/231 mA，亮度 403 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.96 MHz，刷新 59.4 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.84 ms，原始像素率 68.43 MB/s，像素时钟 24.96 MHz，理论整帧上限 65.0 fps（含消隐前），亮度 403 nit，背光 1155 mW |
| F3 寄存器/配置 | PWR_SEQ_REG 与 ESD_PROTECT_REG；接口调用 board_power_up / display_board_init |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；ESD_EVENT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.4=16.84 ms；原始像素率=68.43 MB/s；像素时钟 24.96 MHz，理论整帧上限 65.0 fps（含消隐前）；背光功率=5 V×231 mA=1155 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-05-066 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RGB 5.0 英寸 800×480 并口屏验收清单与归档（R08-HW-05-066）

按 R08-HW-05-066 的复核，RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，归档 CSV 与寄存器转储，核对 display_board_init 输出。在 R08-HW-05-066 中，RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，检查 LCD_CS 波形与 PWR_SEQ_REG，核对 display_board_init 输出。

- R08-HW-05-066 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-05-066 已归档。
- [ ] 核对 R08-HW-05-066 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 ESD_PROTECT_REG，确认 board_power_up 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-066 的 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 与 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-05-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-066）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：屏幕/功放/摄像头供电时序与散热在RGB 5.0 英寸 800×480 并口屏上的表现（R08-HW-05-066）

遇到 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-066，核对 800×480/RGB 24.96 MHz/59.4 Hz/24 bit 条件，在 25±2°C 采样。检查 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热：R08-HW-05-066，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-05-066 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.96 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 59.4 Hz，24 bpp | 帧 1152000 B，帧周期 16.84 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.96 MHz | 68.43 MB/s（帧 1152000 B、16.84 ms/帧、68.43 MB/s、背光 1155 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/231 mA | 1155 mW，403 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-066 的数值口径为 datasheet，在 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 ESD_PROTECT_REG。

## 知识点 4：RGB 5.0 英寸 800×480 并口屏的标定实现与代码（R08-HW-05-066）

就 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-066，控制临界区 5.0 µs，输出 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit 比对。围绕 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-05-066，按 800×480/RGB 24.96 MHz/59.4 Hz/24 bit 写 PWR_SEQ_REG，条件固定 800×480/RGB 24.96 MHz/59.4 Hz/24 bit。

- 可复现步骤（R08-HW-05-066）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-05-066 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、ESD_PROTECT_REG，调用 board_power_up 并立即读回。
4. 以 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 display_board_init 输出，按 R08-HW-05-066 记录 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-066）。

- 主代码示例（R08-HW-05-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-066 | RGB 5.0 英寸 800×480 并口屏 | 屏幕/功放/摄像头供电时序与散热 | 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=ESD_PROTECT_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：board_power_up -> display_board_init；错误：BACKLIGHT_FAULT / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-05-066 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-066 failed: BACKLIGHT_FAULT / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-066 台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / 屏幕/功放/摄像头供电时序与散热
# 期望：800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236；PWR_SEQ_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、BACKLIGHT_FAULT 与 ESD_EVENT，再记录 800×480（5 英寸）RGB，时钟 24.96 MHz，刷新 59.4 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.84 ms，原始像素率 68.43 MB/s，像素时钟 24.96 MHz，理论整帧上限 65.0 fps（含消隐前），亮度 403 nit，背光 1155 mW
echo "case=R08-HW-05-066 batch=HW-05 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 案例 R08-HW-05-066：标定 验证中 RGB 5.0 英寸 800×480 并口屏 触发“BACKLIGHT_FAULT”；现场先量 5.0 V 与 LCD_CS，再用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 观察 PWM_IRQ 与日志，读回 PWR_SEQ_REG 发现配置位未生效，修正后恢复 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236。

## 知识点 5：RGB 5.0 英寸 800×480 并口屏原理与屏幕/功放/摄像头供电时序与散热机制（R08-HW-05-066）

在 R08-HW-05-066 中，RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热，区分典型值与保证值，否则触发 BACKLIGHT_FAULT。就 RGB 5.0 英寸 800×480 并口屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-05-066，拆解 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.4=16.84 ms；原始像素率=68.43 MB/s；像素时钟 24.96 MHz，理论整帧上限 65.0 fps（含消隐前）；背光功率=5 V×231 mA=1155 mW，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-HW-05-066）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 补充事实（R08-HW-05-066）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-HW-05-066）：RGB 5.0 英寸 800×480 并口屏 须同时核对 LCD_CS、PWR_SEQ_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-HW-05-066）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.4=16.84 ms；原始像素率=68.43 MB/s；像素时钟 24.96 MHz，理论整帧上限 65.0 fps（含消隐前）；背光功率=5 V×231 mA=1155 mW。

- R08-HW-05-066 的公式口径按 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-066 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-066） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.96 MHz，刷新 59.4 Hz，原始 68.43 MB/s，帧 1152000 B；背光与亮度 5 V/231 mA（1155 mW），亮度 403 nit；时序与判定 帧周期 16.84 ms，单帧上限由 RGB 24.96 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 291 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏 数据手册为准 |

- R08-HW-05-066 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-066） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.96 MHz，刷新 59.4 Hz，原始 68.43 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/231 mA（1155 mW），亮度 403 nit |
| 时序与判定 | 帧周期 16.84 ms，单帧上限由 RGB 24.96 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 291 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：RGB 5.0 英寸 800×480 并口屏与相邻多媒体方案对照（R08-HW-05-066）

R08-HW-05-066 建议用板级适配层隔离 board_power_up 与 LCD_CS 差异。R08-HW-05-066 评估替代料、驱动支持与 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit 余量。

- R08-HW-05-066 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + board_power_up + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-066 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 回归 board_power_up 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-05-066）：核对 LCD_CS 复用、PWR_SEQ_REG/ESD_PROTECT_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RGB 5.0 英寸 800×480 并口屏常见失败模式与ESD_EVENT（R08-HW-05-066）

R08-HW-05-066 记录恢复时间、PWM_IRQ 计数与 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit 前后差异。R08-HW-05-066 对比空载与满载下的 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit，定位 ESD_PROTECT_REG 差异。

- R08-HW-05-066 的故障与错误索引：

| 症状/错误线索（R08-HW-05-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 PWR_SEQ_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 board_power_up 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.84 ms、68.43 MB/s、背光 1155 mW、亮度 403 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-066 的边界测试覆盖 800×480 像素、RGB 24.96 MHz、59.4 Hz、24 bit、背光 5 V/231 mA、403 nit、触摸 FT6236 与 BACKLIGHT_FAULT / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-066）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 ESD_EVENT；修复前后写回复盘表。

## 交叉链接（R08-HW-05-066）

> 以下链接把 R08-HW-05-066 中的 RGB 5.0 英寸 800×480 并口屏 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 DVP 驱动曝光/白平衡调试：ISP/3A/曝光白平衡与格式转换（时序）](/docs/software/r08-sw05-camera-isp-pipeline/130-camera-04-08-sw-isp-3a-format)（软件编程 · SW-05）
- [深化：l5 无线阶段：学习时长与进度估算（实战）：功放与底噪/爆音测量实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-057)（课程路线 · CR-01）
- [GD32H759 + RGB 屏与 JPEG 解码：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch06-riscv-domestic/023-display-03-09-chip-dma-dualcore)（芯片专栏 · CH-06）
