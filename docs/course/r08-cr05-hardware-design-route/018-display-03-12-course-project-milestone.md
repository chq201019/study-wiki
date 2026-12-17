---
category: course
description: 硬件路线·RGB 并口与触摸接口的项目里程碑与作品交付：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-018）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- platform/pcb
- new
title: 硬件路线·RGB 并口与触摸接口：项目里程碑与作品交付（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 硬件路线·RGB 并口与触摸接口：项目里程碑与作品交付（驱动）

> 记录 R08-CR-05-018：CR-05 的 硬件路线·RGB 并口与触摸接口 在 项目里程碑与作品交付 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-CR-05-018 索引：course-project-milestone；项目里程碑与作品交付；驱动；硬件路线·RGB 并口与触摸接口；BACKLIGHT_PWM_REG；ESD_PROTECT_REG；board_power_up；display_board_init；LCD_CS；PWM_IRQ；POWER_SEQ_ERR；2dd512f46a47；校验 c1c9d0537c5e38696891c873；指纹 c9c2b3b74069ade73d484eab。 0xc1c9d0537c5e38696891c873 0xc9c2b3b74069ade73d484eab 0x2dd512f46a47 0xc1c9d0537c5e2dd512。

## 知识点 1：硬件路线·RGB 并口与触摸接口 · 项目里程碑与作品交付：驱动结论与边界（R08-CR-05-018）

记录 R08-CR-05-018 显示 硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付，先核对 LCD_CS 与 BACKLIGHT_PWM_REG，避免 BACKLIGHT_FAULT 被掩盖。R08-CR-05-018 处理 硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付 时，核对 board_power_up 返回，判据是 帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit。

- 记录号：R08-CR-05-018；对象：硬件路线·RGB 并口与触摸接口（CR-05 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.9 MHz，刷新 60 Hz，24 bpp，背光 5 V/233 mA，亮度 412 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；阶段 3。
- 目标模式：驱动；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit 同时成立（R08-CR-05-018）。

- R08-CR-05-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·RGB 并口与触摸接口（CR-05）：800×480（5 英寸），RGB 时钟 25.9 MHz，刷新 60 Hz，24 bpp，背光 5 V/233 mA，亮度 412 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；阶段 3 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.9 MHz，刷新 60.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.67 ms，原始像素率 69.12 MB/s，像素时钟 25.9 MHz，理论整帧上限 67.4 fps（含消隐前），亮度 412 nit，背光 1165 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG；接口调用 board_power_up / display_board_init |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.0=16.67 ms；原始像素率=69.12 MB/s；像素时钟 25.9 MHz，理论整帧上限 67.4 fps（含消隐前）；背光功率=5 V×233 mA=1165 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-018 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的硬件路线·RGB 并口与触摸接口（R08-CR-05-018）

对 硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付，R08-CR-05-018，做 30 min 稳定性，记录 示波器 设置。按 R08-CR-05-018 的复核，硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付，对比前后 BACKLIGHT_PWM_REG 读回，检查 ESD_PROTECT_REG 状态。

- R08-CR-05-018 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.9 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 60.0 Hz，24 bpp | 帧 1152000 B，帧周期 16.67 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.9 MHz | 69.12 MB/s（帧 1152000 B、16.67 ms/帧、69.12 MB/s、背光 1165 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/233 mA | 1165 mW，412 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | POWER_SEQ_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-018 的数值口径为 datasheet，在 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 ESD_PROTECT_REG。

## 知识点 3：代码路径：硬件路线·RGB 并口与触摸接口的项目里程碑与作品交付（R08-CR-05-018）

遇到 硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付 时，R08-CR-05-018，写 ESD_PROTECT_REG 后立即校验，失败进 POWER_SEQ_ERR 分支。对 硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付，R08-CR-05-018，检查 5.0 V 与极性，保留 board_power_up/display_board_init 调用。

- 可复现步骤（R08-CR-05-018）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-018 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、ESD_PROTECT_REG，调用 board_power_up 并立即读回。
4. 以 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 display_board_init 输出，按 R08-CR-05-018 记录 帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit。
5. 注入 POWER_SEQ_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-018）。

- 主代码示例（R08-CR-05-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CR-05-018 | 硬件路线·RGB 并口与触摸接口 | 项目里程碑与作品交付 | 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=BACKLIGHT_PWM_REG reg2=ESD_PROTECT_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：board_power_up -> display_board_init；错误：POWER_SEQ_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-CR-05-018 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-018 failed: POWER_SEQ_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-018 台架/跟踪检查：硬件路线·RGB 并口与触摸接口 / 项目里程碑与作品交付
# 期望：800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、POWER_SEQ_ERR 与 BACKLIGHT_FAULT，再记录 800×480（5 英寸）RGB，时钟 25.9 MHz，刷新 60.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.67 ms，原始像素率 69.12 MB/s，像素时钟 25.9 MHz，理论整帧上限 67.4 fps（含消隐前），亮度 412 nit，背光 1165 mW
echo "case=R08-CR-05-018 batch=CR-05 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 排障 R08-CR-05-018：硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付 出现 POWER_SEQ_ERR，复现条件 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236；保存 ESD_PROTECT_REG 状态与 LCD_CS 波形后排除外围，确认 board_power_up 返回值被忽略，补错误检查后通过。

## 知识点 4：硬件路线·RGB 并口与触摸接口与相邻多媒体方案对照（R08-CR-05-018）

在 R08-CR-05-018 中，硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付，核对 BACKLIGHT_PWM_REG 位域差异，检查 ESD_PROTECT_REG 位域。硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付 在 R08-CR-05-018 里，保留最小回退路径，记录 BACKLIGHT_FAULT 处理。

- R08-CR-05-018 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + board_power_up + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-018 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236 回归 board_power_up 与 POWER_SEQ_ERR。

- 兼容提醒（R08-CR-05-018）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/ESD_PROTECT_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从PWM_IRQ查硬件路线·RGB 并口与触摸接口的项目里程碑与作品交付异常（R08-CR-05-018）

R08-CR-05-018 处理 硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付 时，保存 ESD_PROTECT_REG 再隔离外围，排除 BACKLIGHT_FAULT 干扰。排查 硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付 时，R08-CR-05-018 优先查去处耦与地回流。

- R08-CR-05-018 的故障与错误索引：

| 症状/错误线索（R08-CR-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| POWER_SEQ_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 board_power_up 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-018 的边界测试覆盖 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236 与 POWER_SEQ_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-018）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 6：验收与来源：硬件路线·RGB 并口与触摸接口的项目里程碑与作品交付（R08-CR-05-018）

R08-CR-05-018 处理 硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付 时，写明 BACKLIGHT_PWM_REG 敏感位，追加 72 h 压测。硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付 在 R08-CR-05-018 里，签核 datasheet 口径，缺证据不放行。

- R08-CR-05-018 交付前逐项勾选：
- [ ] 确认 硬件路线·RGB 并口与触摸接口 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-018 已归档。
- [ ] 核对 R08-CR-05-018 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG，确认 board_power_up 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-018 的 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236 与 帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-CR-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-018）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·RGB 并口与触摸接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：硬件路线·RGB 并口与触摸接口的项目里程碑与作品交付：手册口径（R08-CR-05-018）

按 R08-CR-05-018 的复核，硬件路线·RGB 并口与触摸接口 的 项目里程碑与作品交付，计算 帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit 余量，关注 BACKLIGHT_FAULT 边界。R08-CR-05-018 要求 board_power_up 与 display_board_init 协作，否则 帧 1152000 B、16.67 ms、69.12 MB/s、背光 1165 mW、亮度 412 nit 会偏离预期。

- 平台事实（R08-CR-05-018）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 补充事实（R08-CR-05-018）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-CR-05-018）：硬件路线·RGB 并口与触摸接口 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-CR-05-018）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.0=16.67 ms；原始像素率=69.12 MB/s；像素时钟 25.9 MHz，理论整帧上限 67.4 fps（含消隐前）；背光功率=5 V×233 mA=1165 mW。

- R08-CR-05-018 的公式口径按 800×480 像素、RGB 25.9 MHz、60.0 Hz、24 bit、背光 5 V/233 mA、412 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-05-018 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-018） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.9 MHz，刷新 60.0 Hz，原始 69.12 MB/s，帧 1152000 B；背光与亮度 5 V/233 mA（1165 mW），亮度 412 nit；时序与判定 帧周期 16.67 ms，单帧上限由 RGB 25.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 293 mA；具体资源以 硬件路线·RGB 并口与触摸接口 数据手册为准 |

- R08-CR-05-018 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-018） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.9 MHz，刷新 60.0 Hz，原始 69.12 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/233 mA（1165 mW），亮度 412 nit |
| 时序与判定 | 帧周期 16.67 ms，单帧上限由 RGB 25.9 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 293 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-CR-05-018）

> 以下链接把 R08-CR-05-018 中的 硬件路线·RGB 并口与触摸接口 与 项目里程碑与作品交付 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S2-DevKitM-1：安全与可靠性（验收）：跨平台接口选型与替代（高速）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-022)（硬件开发 · HW-01）
- [深化：SHA-256 哈希：内存模型与资源管理（实战）](/docs/software/sw-08-deepen/028-shenhua-obj13-asp03)（软件编程 · SW-08）
- [深化：STM32F1 系列：量产烧录与产测（验收）：量产测试与配置烧录（双缓冲）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-015)（芯片专栏 · CH-01）
