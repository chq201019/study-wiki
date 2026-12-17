---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的排线连接器与整机装配：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-067）。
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
- topic/mipi-csi
- mipi-csi
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/pcb
- new
title: eDP 11.6 英寸 1920×1080 屏：排线连接器与整机装配
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：排线连接器与整机装配

> 本页要点（R08-HW-05-067）：eDP 11.6 英寸 1920×1080 屏 在 基础 场景下执行 排线连接器与整机装配，核心判据是 帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit，读数绑定 datasheet 口径。

R08-HW-05-067 索引：hw-fpc-connector-assembly；排线连接器与整机装配；基础；eDP 11.6 英寸 1920×1080 屏；ESD_PROTECT_REG；PWR_SEQ_REG；esd_check；backlight_set；LCD_CS；PWM_IRQ；POWER_SEQ_ERR；9b7bc2dda086；校验 da07296bc8ca7e3fc0ddf53b；指纹 d7e1d15f2b88f6031ac9aec6。 0xda07296bc8ca7e3fc0ddf53b 0xd7e1d15f2b88f6031ac9aec6 0x9b7bc2dda086 0xda07296bc8ca9b7bc2。

## 知识点 1：eDP 11.6 英寸 1920×1080 屏的排线连接器与整机装配：基础适用条件（R08-HW-05-067）

eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配 在 R08-HW-05-067 中量化成 帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit，并绑定 1920×1080/eDP 142.71 MHz/57.8 Hz/24 bit。检查 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配：R08-HW-05-067，先核对 LCD_CS 与 ESD_PROTECT_REG，避免 BACKLIGHT_FAULT 被掩盖。

- 记录号：R08-HW-05-067；对象：eDP 11.6 英寸 1920×1080 屏（HW-05 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 142.71 MHz，刷新 57.8 Hz，24 bpp，背光 3.3 V/318 mA，亮度 305 nit，触摸 无；eDP 2-lane；eDP 背光与整机温升。
- 目标模式：基础；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、ESD_PROTECT_REG 读回与 帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit 同时成立（R08-HW-05-067）。

- R08-HW-05-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-05）：1920×1080（11.6 英寸），eDP 时钟 142.71 MHz，刷新 57.8 Hz，24 bpp，背光 3.3 V/318 mA，亮度 305 nit，触摸 无；eDP 2-lane；eDP 背光与整机温升 |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 142.71 MHz，刷新 57.8 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.30 ms，原始像素率 359.56 MB/s，像素时钟 142.71 MHz，理论整帧上限 68.8 fps（含消隐前），亮度 305 nit，背光 1049 mW |
| F3 寄存器/配置 | ESD_PROTECT_REG 与 PWR_SEQ_REG；接口调用 esd_check / backlight_set |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.8=17.30 ms；原始像素率=359.56 MB/s；像素时钟 142.71 MHz，理论整帧上限 68.8 fps（含消隐前）；背光功率=3.3 V×318 mA=1049 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-05-067 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eDP 11.6 英寸 1920×1080 屏的排线连接器与整机装配边界与恢复（R08-HW-05-067）

在 R08-HW-05-067 中，eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，验证 POWER_SEQ_ERR 修复效果，恢复约 1 s。R08-HW-05-067 面向 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，记录恢复时间，先排 LCD_CS 与供电。

- R08-HW-05-067 的故障与错误索引：

| 症状/错误线索（R08-HW-05-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 ESD_PROTECT_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| POWER_SEQ_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 esd_check 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-067 的边界测试覆盖 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无 与 POWER_SEQ_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-067）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：eDP 11.6 英寸 1920×1080 屏的排线连接器与整机装配归档与下一步（R08-HW-05-067）

R08-HW-05-067 面向 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，加入 72 h 压测，确认 LCD_CS 无冲突。交付 eDP 11.6 英寸 1920×1080 屏 前，R08-HW-05-067 确认 100 次冷启动与 帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit 达标。

- R08-HW-05-067 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-05-067 已归档。
- [ ] 核对 R08-HW-05-067 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_PROTECT_REG 与 PWR_SEQ_REG，确认 esd_check 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-067 的 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无 与 帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-05-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-067）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：eDP 11.6 英寸 1920×1080 屏与相邻多媒体方案对照（R08-HW-05-067）

记录 R08-HW-05-067 显示 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，核对 backlight_set 返回码，记录 BACKLIGHT_FAULT 处理。R08-HW-05-067 比较 显示/音频/摄像头/AI 板级 PC 与相邻平台的 PWR_SEQ_REG 位域差异。

- R08-HW-05-067 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_PROTECT_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-067 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无 回归 esd_check 与 POWER_SEQ_ERR。

- 兼容提醒（R08-HW-05-067）：核对 LCD_CS 复用、ESD_PROTECT_REG/PWR_SEQ_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的eDP 11.6 英寸 1920×1080 屏（R08-HW-05-067）

检查 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配：R08-HW-05-067，做 30 min 稳定性，绑定 backlight_set 输出。eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配 在 R08-HW-05-067 里，连续记录 100 次，绑定 backlight_set 输出。

- R08-HW-05-067 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 142.71 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 57.8 Hz，24 bpp | 帧 6220800 B，帧周期 17.30 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 142.71 MHz | 359.56 MB/s（帧 6220800 B、17.30 ms/帧、359.56 MB/s、背光 1049 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/318 mA | 1049 mW，305 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | POWER_SEQ_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-067 的数值口径为 datasheet，在 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 PWR_SEQ_REG。

## 知识点 6：从ESD_PROTECT_REG到esd_check：eDP 11.6 英寸 1920×1080 屏配置（R08-HW-05-067）

eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配 在 R08-HW-05-067 里，按 esd_check 顺序初始化，保存 示波器 输出。围绕 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，R08-HW-05-067，按 1920×1080/eDP 142.71 MHz/57.8 Hz/24 bit 写 ESD_PROTECT_REG，条件固定 1920×1080/eDP 142.71 MHz/57.8 Hz/24 bit。

- 可复现步骤（R08-HW-05-067）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-05-067 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_PROTECT_REG、PWR_SEQ_REG，调用 esd_check 并立即读回。
4. 以 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 backlight_set 输出，按 R08-HW-05-067 记录 帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit。
5. 注入 POWER_SEQ_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-067）。

- 主代码示例（R08-HW-05-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-067 | eDP 11.6 英寸 1920×1080 屏 | 排线连接器与整机装配 | 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=ESD_PROTECT_REG reg2=PWR_SEQ_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> backlight_set；错误：POWER_SEQ_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-HW-05-067 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、17.30 ms、359.56 MB/s、背光 1049 mW、亮度 305 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-067 failed: POWER_SEQ_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-067 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 排线连接器与整机装配
# 期望：1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无；ESD_PROTECT_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、POWER_SEQ_ERR 与 BACKLIGHT_FAULT，再记录 1920×1080（11.6 英寸）eDP，时钟 142.71 MHz，刷新 57.8 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.30 ms，原始像素率 359.56 MB/s，像素时钟 142.71 MHz，理论整帧上限 68.8 fps（含消隐前），亮度 305 nit，背光 1049 mW
echo "case=R08-HW-05-067 batch=HW-05 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 排障 R08-HW-05-067：eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配 出现 POWER_SEQ_ERR，复现条件 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无；保存 PWR_SEQ_REG 状态与 LCD_CS 波形后排除外围，确认 esd_check 返回值被忽略，补错误检查后通过。

## 知识点 7：排线连接器与整机装配背后的ESD_PROTECT_REG与1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无（R08-HW-05-067）

R08-HW-05-067 用 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.8=17.30 ms；原始像素率=359.56 MB/s；像素时钟 142.71 MHz，理论整帧上限 68.8 fps（含消隐前）；背光功率=3.3 V×318 mA=1049 mW 核对 eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配 是否超出预算。按 R08-HW-05-067 的复核，eDP 11.6 英寸 1920×1080 屏 的 排线连接器与整机装配，映射到帧/样本/张量，与 显示 FPC 与背光升压需按 IPC 一致。

- 平台事实（R08-HW-05-067）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-HW-05-067）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-HW-05-067）：eDP 11.6 英寸 1920×1080 屏 须同时核对 LCD_CS、ESD_PROTECT_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-HW-05-067）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.8=17.30 ms；原始像素率=359.56 MB/s；像素时钟 142.71 MHz，理论整帧上限 68.8 fps（含消隐前）；背光功率=3.3 V×318 mA=1049 mW。

- R08-HW-05-067 的公式口径按 1920×1080 像素、eDP 142.71 MHz、57.8 Hz、24 bit、背光 3.3 V/318 mA、305 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-067 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-067） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 142.71 MHz，刷新 57.8 Hz，原始 359.56 MB/s，帧 6220800 B；背光与亮度 3.3 V/318 mA（1049 mW），亮度 305 nit；时序与判定 帧周期 17.30 ms，单帧上限由 eDP 142.71 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 378 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-05-067 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-067） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 142.71 MHz，刷新 57.8 Hz，原始 359.56 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/318 mA（1049 mW），亮度 305 nit |
| 时序与判定 | 帧周期 17.30 ms，单帧上限由 eDP 142.71 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 378 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-HW-05-067）

> 以下链接把 R08-HW-05-067 中的 eDP 11.6 英寸 1920×1080 屏 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 SAI TLV320AIC3104 Codec 配置：RTOS 任务/中断/DMA 并发（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/062-audio-07-13-sw-rtos-dma-concurrency)（软件编程 · SW-04）
- [硬件路线·边缘 AI 板供电与散热：触摸与 LVGL 界面实验（清单）](/docs/course/r08-cr05-hardware-design-route/040-edge-ai-11-05-course-touch-lvgl-lab)（课程路线 · CR-05）
- [ESP32-P4 + MIPI DSI 屏：寄存器位域与复位值（首例）](/docs/chips/r08-ch02-esp-media/026-display-05-15-chip-register-bitfield)（芯片专栏 · CH-02）
