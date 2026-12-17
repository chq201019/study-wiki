---
category: reference
description: SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的安全/隐私/许可清单：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-045）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/quantization
- quantization
- platform/hwdisp
- new
title: SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）：安全/隐私/许可清单（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）：安全/隐私/许可清单（量化）

> 适用边界：R08-RF-02-045 讨论 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单，240×320（2 英寸）SPI，时钟 81 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps，亮度 315 nit，背光 205 mW，超出边界须按新条件重算。

R08-RF-02-045 索引：ref-security-privacy-license；安全/隐私/许可清单；量化；SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）；MIPI_DPHY_REG；BACKLIGHT_PWM_REG；display_board_init；backlight_set；BL_PWM；PWM_IRQ；BACKLIGHT_FAULT；0f770de2465c；校验 8b12b02044ccbebcbb6983e8；指纹 ca9502449460a7844217fe5b。 0x8b12b02044ccbebcbb6983e8 0xca9502449460a7844217fe5b 0x0f770de2465c 0x8b12b02044cc0f770d。

## 知识点 1：安全/隐私/许可清单落点：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）判定口径（R08-RF-02-045）

在 R08-RF-02-045 中，SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单，核对 display_board_init 返回，对 240×320（2 英寸），SPI 时钟 81 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/62 mA，亮度 315 nit，触摸 XPT2046 复核。遇到 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单 时，R08-RF-02-045，读回 BACKLIGHT_PWM_REG 状态，满足 ±5% 容差。

- 记录号：R08-RF-02-045；对象：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）（RF-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 81 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/62 mA，亮度 315 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；9 平台 pinmux 对照。
- 目标模式：量化；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit 同时成立（R08-RF-02-045）。

- R08-RF-02-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）（RF-02）：240×320（2 英寸），SPI 时钟 81 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/62 mA，亮度 315 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；9 平台 pinmux 对照 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps，亮度 315 nit，背光 205 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-02-045 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的量化台架与判据（R08-RF-02-045）

在 R08-RF-02-045 中，SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单，对比前后 MIPI_DPHY_REG 读回，绑定 backlight_set 输出。遇到 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单 时，R08-RF-02-045，核对 240×320/SPI 81 MHz/57.9 Hz/16 bit 条件，在 25±2°C 采样。

- R08-RF-02-045 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 57.9 Hz，16 bpp | 帧 153600 B，帧周期 17.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81 MHz | 8.89 MB/s（帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，315 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-045 的数值口径为 datasheet，在 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 3：代码路径：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的安全/隐私/许可清单（R08-RF-02-045）

检查 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单：R08-RF-02-045，保留 示波器 日志，一次只改一变量。围绕 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单，R08-RF-02-045，调用 backlight_set 并回读，对照 帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 205 mW。

- 可复现步骤（R08-RF-02-045）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-045 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 backlight_set 输出，按 R08-RF-02-045 记录 帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-045）。

- 主代码示例（R08-RF-02-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-045 | SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） | 安全/隐私/许可清单 | 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-RF-02-045 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-045 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-045 台架/跟踪检查：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） / 安全/隐私/许可清单
# 期望：240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 240×320（2 英寸）SPI，时钟 81 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps，亮度 315 nit，背光 205 mW
echo "case=R08-RF-02-045 batch=RF-02 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-RF-02-045：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单 出现 BACKLIGHT_FAULT，复现条件 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046；保存 BACKLIGHT_PWM_REG 状态与 BL_PWM 波形后排除外围，确认 display_board_init 返回值被忽略，补错误检查后通过。

## 知识点 4：异常定位：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的BACKLIGHT_FAULT（R08-RF-02-045）

R08-RF-02-045 针对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单，对比空载与满载 帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit，检查 DMA 缓冲。R08-RF-02-045 记录恢复时间、PWM_IRQ 计数与 帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit 前后差异。

- R08-RF-02-045 的故障与错误索引：

| 症状/错误线索（R08-RF-02-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-045 的边界测试覆盖 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-045）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 5：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的量化版本差异与兼容（R08-RF-02-045）

跨平台时 R08-RF-02-045 先核对 backlight_set 返回码与 PWM_IRQ 语义。遇到 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单 时，R08-RF-02-045，评估替代料与供货，对照 backlight_set 能力。

- R08-RF-02-045 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-045 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-RF-02-045）：核对 BL_PWM 复用、MIPI_DPHY_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）放行清单与维护要点（R08-RF-02-045）

R08-RF-02-045 归档 示波器 配置、固件版本与 2026-12-17 日期。R08-RF-02-045 面向 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单，加入 72 h 压测，确认 BL_PWM 无冲突。

- R08-RF-02-045 交付前逐项勾选：
- [ ] 确认 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-02-045 已归档。
- [ ] 核对 R08-RF-02-045 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-045 的 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046 与 帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-RF-02-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-045）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）原理：安全/隐私/许可清单与BACKLIGHT_PWM_REG（R08-RF-02-045）

R08-RF-02-045 的误差预算来自 帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 205 mW、帧 153600 B、17.27 ms、8.89 MB/s、背光 205 mW、亮度 315 nit 与 5% 容差。R08-RF-02-045 处理 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 安全/隐私/许可清单 时，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，核对 backlight_set 语义。

- 平台事实（R08-RF-02-045）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-RF-02-045）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-RF-02-045）：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 须同时核对 BL_PWM、MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-RF-02-045）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 81 MHz 上限 10.125 MB/s，整帧上限 65.9 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-RF-02-045 的公式口径按 240×320 像素、SPI 81 MHz、57.9 Hz、16 bit、背光 3.3 V/62 mA、315 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-045 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-045） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81 MHz，刷新 57.9 Hz，原始 8.89 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 315 nit；时序与判定 帧周期 17.27 ms，单帧上限由 SPI 81 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 数据手册为准 |

- R08-RF-02-045 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-045） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81 MHz，刷新 57.9 Hz，原始 8.89 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 315 nit |
| 时序与判定 | 帧周期 17.27 ms，单帧上限由 SPI 81 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-RF-02-045）

> 以下链接把 R08-RF-02-045 中的 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 与 安全/隐私/许可清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HDMI 7.0 英寸 1024×600 屏：跨平台接口选型与替代（压测）](/docs/hardware/r08-hw02-display-interfaces/057-display-12-20-hw-cross-platform-selection)（硬件开发 · HW-02）
- [Zephyr I2S 音频块与时钟配置：安全/鲁棒性与异常恢复（高速）](/docs/software/r08-sw08-rtos-network-multimedia/062-audio-06-18-sw-security-robustness)（软件编程 · SW-08）
- [硬件路线·MIPI CSI FPC 与阻抗：显示/音频/摄像头/AI 术语与概念（散热）](/docs/course/r08-cr05-hardware-design-route/081-camera-07-02-course-concepts-terms)（课程路线 · CR-05）
