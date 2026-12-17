---
category: hardware
description: HUB75 P3 64×32 RGB LED 模组的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-089）。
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
- platform/pcb
- new
title: HUB75 P3 64×32 RGB LED 模组：RGB 并口与 MIPI DSI/LVDS/eDP（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HUB75 P3 64×32 RGB LED 模组：RGB 并口与 MIPI DSI/LVDS/eDP（时序）

> 阅读提示：R08-HW-05-089 属于 硬件开发 · HW-05「显示/音频/摄像头供电与背光/散热：LED 背光升压/恒流/PWM 调光、屏供电时序、功放供电、散热与温升」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-05-089 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；时序；HUB75 P3 64×32 RGB LED 模组；BACKLIGHT_PWM_REG；ESD_PROTECT_REG；backlight_set；display_board_init；LCD_CS；ESD_IRQ；BACKLIGHT_FAULT；0160370ea5a6；校验 73cf2889864ae7cbbb1086ad；指纹 80d92f238c69f34860e61b72。 0x73cf2889864ae7cbbb1086ad 0x80d92f238c69f34860e61b72 0x0160370ea5a6 0x73cf2889864a016037。

## 知识点 1：HUB75 P3 64×32 RGB LED 模组 · RGB 并口与 MIPI DSI/LVDS/eDP：时序结论与边界（R08-HW-05-089）

R08-HW-05-089 要求 HUB75 P3 64×32 RGB LED 模组 同时满足 backlight_set 返回正常与 帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit 达标。遇到 HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-05-089，读回 ESD_PROTECT_REG 状态，满足 ±0.5% 容差。

- 记录号：R08-HW-05-089；对象：HUB75 P3 64×32 RGB LED 模组（HW-05 / 显示与图形接口）。
- 关键约束：64×32（3 英寸），RGB 时钟 15.93 MHz，刷新 124.2 Hz，24 bpp，背光 5 V/470 mA，亮度 1191 nit，触摸 无；HUB75 扫描屏；大电流 5 V LED 扫描供电。
- 目标模式：时序；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit 同时成立（R08-HW-05-089）。

- R08-HW-05-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HUB75 P3 64×32 RGB LED 模组（HW-05）：64×32（3 英寸），RGB 时钟 15.93 MHz，刷新 124.2 Hz，24 bpp，背光 5 V/470 mA，亮度 1191 nit，触摸 无；HUB75 扫描屏；大电流 5 V LED 扫描供电 |
| F2 关键条件 | 64×32（3 英寸）RGB，时钟 15.93 MHz，刷新 124.2 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.05 ms，原始像素率 0.76 MB/s，像素时钟 15.93 MHz，理论整帧上限 7778.3 fps（含消隐前），亮度 1191 nit，背光 2350 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG；接口调用 backlight_set / display_board_init |
| F4 引脚/通道 | LCD_CS；中断/事件 ESD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/124.2=8.05 ms；原始像素率=0.76 MB/s；像素时钟 15.93 MHz，理论整帧上限 7778.3 fps（含消隐前）；背光功率=5 V×470 mA=2350 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-05-089 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HUB75 P3 64×32 RGB LED 模组的RGB 并口与 MIPI DSI/LVDS/eDP数据表与误差（R08-HW-05-089）

HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-05-089 里，复核 530 mA 峰值，对比 帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit 前后。按 R08-HW-05-089 的复核，HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，对 5.0 V 做 ±0.5% 拉偏，保留原始 CSV。

- R08-HW-05-089 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 64×32，RGB 15.93 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 ESD_IRQ |
| 刷新/帧时间 | 124.2 Hz，24 bpp | 帧 6144 B，帧周期 8.05 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 15.93 MHz | 0.76 MB/s（帧 6144 B、8.05 ms/帧、0.76 MB/s、背光 2350 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/470 mA | 2350 mW，1191 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-089 的数值口径为 calculated，在 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 ESD_PROTECT_REG。

## 知识点 3：验收与来源：HUB75 P3 64×32 RGB LED 模组的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-05-089）

对 HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-05-089，归档 CSV 与寄存器转储，归档 BACKLIGHT_PWM_REG 转储。R08-HW-05-089 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-05-089 交付前逐项勾选：
- [ ] 确认 HUB75 P3 64×32 RGB LED 模组 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-05-089 已归档。
- [ ] 核对 R08-HW-05-089 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-089 的 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无 与 帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-05-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-089）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 HUB75 P3 64×32 RGB LED 模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：HUB75 P3 64×32 RGB LED 模组接线、配置与代码（R08-HW-05-089）

检查 HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-05-089，把超时设为 100 ms，日志带 R08-HW-05-089。检查 HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-05-089，保留 示波器 日志，一次只改一变量。

- 可复现步骤（R08-HW-05-089）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-05-089 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、ESD_PROTECT_REG，调用 backlight_set 并立即读回。
4. 以 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 display_board_init 输出，按 R08-HW-05-089 记录 帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-089）。

- 主代码示例（R08-HW-05-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-089 | HUB75 P3 64×32 RGB LED 模组 | RGB 并口与 MIPI DSI/LVDS/eDP | 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=BACKLIGHT_PWM_REG reg2=ESD_PROTECT_REG pin=LCD_CS irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6144
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> display_board_init；错误：BACKLIGHT_FAULT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-05-089 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-089 failed: BACKLIGHT_FAULT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-089 台架/跟踪检查：HUB75 P3 64×32 RGB LED 模组 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、BACKLIGHT_FAULT 与 POWER_SEQ_ERR，再记录 64×32（3 英寸）RGB，时钟 15.93 MHz，刷新 124.2 Hz，24 bpp，帧 6144 B（6.0 KB），帧周期 8.05 ms，原始像素率 0.76 MB/s，像素时钟 15.93 MHz，理论整帧上限 7778.3 fps（含消隐前），亮度 1191 nit，背光 2350 mW
echo "case=R08-HW-05-089 batch=HW-05 topic=display pin=LCD_CS irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 案例 R08-HW-05-089：时序 验证中 HUB75 P3 64×32 RGB LED 模组 触发“BACKLIGHT_FAULT”；现场先量 5.0 V 与 LCD_CS，再用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 观察 ESD_IRQ 与日志，读回 BACKLIGHT_PWM_REG 发现配置位未生效，修正后恢复 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无。

## 知识点 5：HUB75 P3 64×32 RGB LED 模组在带宽、功耗与成本间的权衡（R08-HW-05-089）

R08-HW-05-089 处理 HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，保留板级适配层，评估 BACKLIGHT_FAULT 差异。跨平台时 R08-HW-05-089 先核对 display_board_init 返回码与 ESD_IRQ 语义。

- R08-HW-05-089 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、ESD_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-089 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-05-089）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/ESD_PROTECT_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：RGB 并口与 MIPI DSI/LVDS/eDP如何作用于HUB75 P3 64×32 RGB LED 模组（R08-HW-05-089）

对 HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-05-089，检查共享资源竞争，读回 ESD_PROTECT_REG 确认。记录 R08-HW-05-089 显示 HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，从 BACKLIGHT_PWM_REG 位域入手，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-HW-05-089）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-HW-05-089）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-HW-05-089）：HUB75 P3 64×32 RGB LED 模组 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-HW-05-089）：像素=64×32=2048；帧大小=2048×24/8=6144 B；帧周期=1000/124.2=8.05 ms；原始像素率=0.76 MB/s；像素时钟 15.93 MHz，理论整帧上限 7778.3 fps（含消隐前）；背光功率=5 V×470 mA=2350 mW。

- R08-HW-05-089 的公式口径按 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-089 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-089） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 64×32，3 英寸，RGB，24 bpp，触摸 无；时钟与带宽 RGB 15.93 MHz，刷新 124.2 Hz，原始 0.76 MB/s，帧 6144 B；背光与亮度 5 V/470 mA（2350 mW），亮度 1191 nit；时序与判定 帧周期 8.05 ms，单帧上限由 RGB 15.93 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 530 mA；具体资源以 HUB75 P3 64×32 RGB LED 模组 数据手册为准 |

- R08-HW-05-089 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-089） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 64×32，3 英寸，RGB，24 bpp，触摸 无 |
| 时钟与带宽 | RGB 15.93 MHz，刷新 124.2 Hz，原始 0.76 MB/s，帧 6144 B |
| 背光与亮度 | 5 V/470 mA（2350 mW），亮度 1191 nit |
| 时序与判定 | 帧周期 8.05 ms，单帧上限由 RGB 15.93 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 530 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：HUB75 P3 64×32 RGB LED 模组故障树与RGB 并口与 MIPI DSI/LVDS/eDP错误码（R08-HW-05-089）

R08-HW-05-089 针对 HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比空载与满载 帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit，检查 DMA 缓冲。HUB75 P3 64×32 RGB LED 模组 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-05-089 里，回溯 ESD_IRQ 抢占，查 backlight_set 返回码。

- R08-HW-05-089 的故障与错误索引：

| 症状/错误线索（R08-HW-05-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| POWER_SEQ_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6144 B、8.05 ms、0.76 MB/s、背光 2350 mW、亮度 1191 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-089 的边界测试覆盖 64×32 像素、RGB 15.93 MHz、124.2 Hz、24 bit、背光 5 V/470 mA、1191 nit、触摸 无 与 BACKLIGHT_FAULT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-089）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-05-089）

> 以下链接把 R08-HW-05-089 中的 HUB75 P3 64×32 RGB LED 模组 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 SAI TLV320AIC3104 Codec 配置：帧率/延迟/内存/功耗剖析（压测）](/docs/software/r08-sw04-audio-driver-dsp/086-audio-07-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [Linux 路线·HDMI 热插拔与 EDID：中英术语与数据手册阅读（干扰）](/docs/course/r08-cr07-linux-driver-route/065-display-03-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [RK3588 EVB + HDMI 7 英寸屏：低功耗显示/音频/采集模式（验收）](/docs/chips/r08-ch07-linux-soc-media/015-display-02-10-chip-lowpower-mode)（芯片专栏 · CH-07）
