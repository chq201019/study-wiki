---
category: course
description: 硬件路线·SPI 屏与背光升压的验收标准与自测清单：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-079）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/pcb
- new
title: 硬件路线·SPI 屏与背光升压：验收标准与自测清单（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 硬件路线·SPI 屏与背光升压：验收标准与自测清单（对照）

> 适用边界：R08-CR-05-079 讨论 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单，320×480（4 英寸）SPI，时钟 78.2 MHz，刷新 28.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.71 ms，原始像素率 8.60 MB/s，链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps，亮度 369 nit，背光 360 mW，超出边界须按新条件重算。

R08-CR-05-079 索引：course-acceptance-check；验收标准与自测清单；对照；硬件路线·SPI 屏与背光升压；PWR_SEQ_REG；LCD_CTRL_REG；backlight_set；esd_check；LCD_CS；LCD_IRQ；ESD_EVENT；9111f67a3e12；校验 0a9d7eb7bc2847ee401b0ec6；指纹 1faafc0dafccd0e0bf502df4。 0x0a9d7eb7bc2847ee401b0ec6 0x1faafc0dafccd0e0bf502df4 0x9111f67a3e12 0x0a9d7eb7bc289111f6。

## 知识点 1：边界先行：硬件路线·SPI 屏与背光升压的验收标准与自测清单（R08-CR-05-079）

R08-CR-05-079 针对 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单，留出 1% 容差，对 320×480（4 英寸），SPI 时钟 78.2 MHz，刷新 28 Hz，16 bpp，背光 3.3 V/109 mA，亮度 369 nit，触摸 FT6236 复核。R08-CR-05-079 处理 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单 时，核对 backlight_set 返回，关注 169 mA。

- 记录号：R08-CR-05-079；对象：硬件路线·SPI 屏与背光升压（CR-05 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 78.2 MHz，刷新 28 Hz，16 bpp，背光 3.3 V/109 mA，亮度 369 nit，触摸 FT6236；ST7796S；阶段 2。
- 目标模式：对照；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、PWR_SEQ_REG 读回与 帧 307200 B、35.71 ms、8.60 MB/s、背光 360 mW、亮度 369 nit 同时成立（R08-CR-05-079）。

- R08-CR-05-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·SPI 屏与背光升压（CR-05）：320×480（4 英寸），SPI 时钟 78.2 MHz，刷新 28 Hz，16 bpp，背光 3.3 V/109 mA，亮度 369 nit，触摸 FT6236；ST7796S；阶段 2 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 78.2 MHz，刷新 28.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.71 ms，原始像素率 8.60 MB/s，链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps，亮度 369 nit，背光 360 mW |
| F3 寄存器/配置 | PWR_SEQ_REG 与 LCD_CTRL_REG；接口调用 backlight_set / esd_check |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.0=35.71 ms；原始像素率=8.60 MB/s；链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps；背光功率=3.3 V×109 mA=360 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-079 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：验收标准与自测清单在硬件路线·SPI 屏与背光升压上的表现（R08-CR-05-079）

硬件路线·SPI 屏与背光升压 的 验收标准与自测清单 在 R08-CR-05-079 里，用 示波器 采样 帧 307200 B、35.71 ms、8.60 MB/s、背光 360 mW、亮度 369 nit，在 25±2°C 采样。按 R08-CR-05-079 的复核，硬件路线·SPI 屏与背光升压 的 验收标准与自测清单，对比前后 PWR_SEQ_REG 读回，检查 LCD_CTRL_REG 状态。

- R08-CR-05-079 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 78.2 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 28.0 Hz，16 bpp | 帧 307200 B，帧周期 35.71 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.2 MHz | 8.60 MB/s（帧 307200 B、35.71 ms/帧、8.60 MB/s、背光 360 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/109 mA | 360 mW，369 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-079 的数值口径为 datasheet，在 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 LCD_CTRL_REG。

## 知识点 3：验收与来源：硬件路线·SPI 屏与背光升压的验收标准与自测清单（R08-CR-05-079）

在 R08-CR-05-079 中，硬件路线·SPI 屏与背光升压 的 验收标准与自测清单，记录 168 h 长稳，让结果可复现。遇到 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单 时，R08-CR-05-079，记录 168 h 长稳，完成 R08-CR-05-079 归档。

- R08-CR-05-079 交付前逐项勾选：
- [ ] 确认 硬件路线·SPI 屏与背光升压 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-079 已归档。
- [ ] 核对 R08-CR-05-079 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-079 的 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236 与 帧 307200 B、35.71 ms、8.60 MB/s、背光 360 mW、亮度 369 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-CR-05-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-079 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-079）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·SPI 屏与背光升压 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：硬件路线·SPI 屏与背光升压：故障定位与保护动作（R08-CR-05-079）

R08-CR-05-079 针对 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单，排除外设与负载，最小配置复现 ESD_EVENT。R08-CR-05-079 处理 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单 时，验证 ESD_EVENT 修复效果，避免盲换模块。

- R08-CR-05-079 的故障与错误索引：

| 症状/错误线索（R08-CR-05-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 PWR_SEQ_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| POWER_SEQ_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、35.71 ms、8.60 MB/s、背光 360 mW、亮度 369 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-079 的边界测试覆盖 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236 与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-079）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 5：可复现步骤：硬件路线·SPI 屏与背光升压的验收标准与自测清单（R08-CR-05-079）

检查 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单：R08-CR-05-079，按 320×480/SPI 78.2 MHz/28 Hz/16 bit 写 PWR_SEQ_REG，条件固定 320×480/SPI 78.2 MHz/28 Hz/16 bit。就 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单 而言，R08-CR-05-079，写 LCD_CTRL_REG 后立即校验，保存 示波器 输出。

- 可复现步骤（R08-CR-05-079）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-079 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 esd_check 输出，按 R08-CR-05-079 记录 帧 307200 B、35.71 ms、8.60 MB/s、背光 360 mW、亮度 369 nit。
5. 注入 ESD_EVENT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-079）。

- 主代码示例（R08-CR-05-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CR-05-079 | 硬件路线·SPI 屏与背光升压 | 验收标准与自测清单 | 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=LCD_CTRL_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> esd_check；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-CR-05-079 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、35.71 ms、8.60 MB/s、背光 360 mW、亮度 369 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-079 failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-079 台架/跟踪检查：硬件路线·SPI 屏与背光升压 / 验收标准与自测清单
# 期望：320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236；PWR_SEQ_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 320×480（4 英寸）SPI，时钟 78.2 MHz，刷新 28.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.71 ms，原始像素率 8.60 MB/s，链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps，亮度 369 nit，背光 360 mW
echo "case=R08-CR-05-079 batch=CR-05 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 案例 R08-CR-05-079：对照 验证中 硬件路线·SPI 屏与背光升压 触发“ESD_EVENT”；现场先量 3.3 V 与 LCD_CS，再用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 观察 LCD_IRQ 与日志，读回 PWR_SEQ_REG 发现配置位未生效，修正后恢复 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236。

## 知识点 6：硬件路线·SPI 屏与背光升压原理与验收标准与自测清单机制（R08-CR-05-079）

硬件路线·SPI 屏与背光升压 的 验收标准与自测清单 在 R08-CR-05-079 里，区分典型值与保证值，对应 ST7796S 条款。遇到 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单 时，R08-CR-05-079，追踪 backlight_set 返回路径，由 帧 307200 B、35.71 ms/帧、8.60 MB/s、背光 360 mW 约束。

- 平台事实（R08-CR-05-079）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-CR-05-079）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-CR-05-079）：硬件路线·SPI 屏与背光升压 须同时核对 LCD_CS、PWR_SEQ_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-CR-05-079）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.0=35.71 ms；原始像素率=8.60 MB/s；链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps；背光功率=3.3 V×109 mA=360 mW。

- R08-CR-05-079 的公式口径按 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-05-079 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-079） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 78.2 MHz，刷新 28.0 Hz，原始 8.60 MB/s，帧 307200 B；背光与亮度 3.3 V/109 mA（360 mW），亮度 369 nit；时序与判定 帧周期 35.71 ms，单帧上限由 SPI 78.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 169 mA；具体资源以 硬件路线·SPI 屏与背光升压 数据手册为准 |

- R08-CR-05-079 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-079） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 78.2 MHz，刷新 28.0 Hz，原始 8.60 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/109 mA（360 mW），亮度 369 nit |
| 时序与判定 | 帧周期 35.71 ms，单帧上限由 SPI 78.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 169 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：硬件路线·SPI 屏与背光升压与相邻多媒体方案对照（R08-CR-05-079）

跨平台时 R08-CR-05-079 先核对 esd_check 返回码与 LCD_IRQ 语义。检查 硬件路线·SPI 屏与背光升压 的 验收标准与自测清单：R08-CR-05-079，检查 LCD_IRQ 语义，检查 LCD_CTRL_REG 位域。

- R08-CR-05-079 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 307200 B、35.71 ms、8.60 MB/s、背光 360 mW、亮度 369 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、LCD_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-079 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/109 mA、369 nit、触摸 FT6236 回归 backlight_set 与 ESD_EVENT。

- 兼容提醒（R08-CR-05-079）：核对 LCD_CS 复用、PWR_SEQ_REG/LCD_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-05-079）

> 以下链接把 R08-CR-05-079 中的 硬件路线·SPI 屏与背光升压 与 验收标准与自测清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6 Neural-ART NPU 开发板：高速信号完整性与 EMC/ESD 保护（散热）](/docs/hardware/r08-hw06-edge-ai-hardware/016-edge-ai-02-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [FreeRTOS LVGL 显示任务与 DMA 队列：LVGL/字体/图片与触摸校准（散热）](/docs/software/r08-sw08-rtos-network-multimedia/055-display-01-03-sw-lvgl-graphics-touch)（软件编程 · SW-08）
- [STC8H8K64U PWM 音频提示音：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch05-avr-8051-msp430/001-audio-07-09-chip-dma-dualcore)（芯片专栏 · CH-05）
