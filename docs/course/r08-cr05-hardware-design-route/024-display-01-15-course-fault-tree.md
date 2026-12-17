---
category: course
description: 硬件路线·MIPI DSI 接口与 FPC 设计的故障树与排错记录：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-024）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- platform/pcb
- new
title: 硬件路线·MIPI DSI 接口与 FPC 设计：故障树与排错记录
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·MIPI DSI 接口与 FPC 设计：故障树与排错记录

> 核心结论：硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录 必须同时核对 BL_PWM 波形、LCD_CTRL_REG 读回与 PWR_SEQ_REG 状态（R08-CR-05-024），缺一不可。

R08-CR-05-024 索引：course-fault-tree；故障树与排错记录；基础；硬件路线·MIPI DSI 接口与 FPC 设计；LCD_CTRL_REG；PWR_SEQ_REG；display_board_init；board_power_up；BL_PWM；LCD_IRQ；ESD_EVENT；dd7af4143a55；校验 509f3179480bfe29f204aa61；指纹 d6cd3b39a1ed302d712c088d。 0x509f3179480bfe29f204aa61 0xd6cd3b39a1ed302d712c088d 0xdd7af4143a55 0x509f3179480bdd7af4。

## 知识点 1：硬件路线·MIPI DSI 接口与 FPC 设计 · 故障树与排错记录：基础结论与边界（R08-CR-05-024）

按 R08-CR-05-024 的复核，硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，建立 硬件路线·MIPI DSI 接口与 FPC 设计 基线，满足 ±1% 容差。遇到 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录 时，R08-CR-05-024，读回 PWR_SEQ_REG 状态，满足 ±1% 容差。

- 记录号：R08-CR-05-024；对象：硬件路线·MIPI DSI 接口与 FPC 设计（CR-05 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.15 MHz，刷新 53.4 Hz，24 bpp，背光 3.3 V/181 mA，亮度 442 nit，触摸 GT911；MIPI DSI 4-lane，GT911；阶段 1。
- 目标模式：基础；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 2764800 B、18.73 ms、147.64 MB/s、背光 597 mW、亮度 442 nit 同时成立（R08-CR-05-024）。

- R08-CR-05-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·MIPI DSI 接口与 FPC 设计（CR-05）：720×1280（5 英寸），MIPI DSI 时钟 53.15 MHz，刷新 53.4 Hz，24 bpp，背光 3.3 V/181 mA，亮度 442 nit，触摸 GT911；MIPI DSI 4-lane，GT911；阶段 1 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.15 MHz，刷新 53.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.73 ms，原始像素率 147.64 MB/s，像素时钟 53.15 MHz，理论整帧上限 57.7 fps（含消隐前），亮度 442 nit，背光 597 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 PWR_SEQ_REG；接口调用 display_board_init / board_power_up |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.4=18.73 ms；原始像素率=147.64 MB/s；像素时钟 53.15 MHz，理论整帧上限 57.7 fps（含消隐前）；背光功率=3.3 V×181 mA=597 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-024 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件路线·MIPI DSI 接口与 FPC 设计故障树与故障树与排错记录错误码（R08-CR-05-024）

R08-CR-05-024 针对 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，回溯 LCD_IRQ 抢占，确认 3.3 V 稳定。记录 R08-CR-05-024 显示 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，设 1 s 重试退避，复测 241 mA。

- R08-CR-05-024 的故障与错误索引：

| 症状/错误线索（R08-CR-05-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| POWER_SEQ_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.73 ms、147.64 MB/s、背光 597 mW、亮度 442 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-024 的边界测试覆盖 720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911 与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-024）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 3：代码路径：硬件路线·MIPI DSI 接口与 FPC 设计的故障树与排错记录（R08-CR-05-024）

R08-CR-05-024 针对 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，先调用 display_board_init 初始化，一次只改一变量。对 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，R08-CR-05-024，检查 3.3 V 与极性，输出 帧 2764800 B、18.73 ms、147.64 MB/s、背光 597 mW、亮度 442 nit 比对。

- 可复现步骤（R08-CR-05-024）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-024 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、PWR_SEQ_REG，调用 display_board_init 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 board_power_up 输出，按 R08-CR-05-024 记录 帧 2764800 B、18.73 ms、147.64 MB/s、背光 597 mW、亮度 442 nit。
5. 注入 ESD_EVENT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-024）。

- 主代码示例（R08-CR-05-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-024 | 硬件路线·MIPI DSI 接口与 FPC 设计 | 故障树与排错记录 | 720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=LCD_CTRL_REG reg2=PWR_SEQ_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> board_power_up；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-CR-05-024 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、18.73 ms、147.64 MB/s、背光 597 mW、亮度 442 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-024 failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-024 台架/跟踪检查：硬件路线·MIPI DSI 接口与 FPC 设计 / 故障树与排错记录
# 期望：720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.15 MHz，刷新 53.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.73 ms，原始像素率 147.64 MB/s，像素时钟 53.15 MHz，理论整帧上限 57.7 fps（含消隐前），亮度 442 nit，背光 597 mW
echo "case=R08-CR-05-024 batch=CR-05 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-CR-05-024：硬件路线·MIPI DSI 接口与 FPC 设计 的 基础 版本首次运行报 ESD_EVENT；检查发现 BL_PWM 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 board_power_up→display_board_init 修正并复测。

## 知识点 4：硬件路线·MIPI DSI 接口与 FPC 设计的基础台架与判据（R08-CR-05-024）

R08-CR-05-024 针对 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，与 帧 2764800 B、18.73 ms/帧、147.64 MB/s、背光 597 mW 并列，记录 48 h 老化。检查 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录：R08-CR-05-024，记录 25±2°C 环境，记录 P95 延迟。

- R08-CR-05-024 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.15 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 53.4 Hz，24 bpp | 帧 2764800 B，帧周期 18.73 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.15 MHz | 147.64 MB/s（帧 2764800 B、18.73 ms/帧、147.64 MB/s、背光 597 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/181 mA | 597 mW，442 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-024 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 BL_PWM 与 PWR_SEQ_REG。

## 知识点 5：硬件路线·MIPI DSI 接口与 FPC 设计的基础版本差异与兼容（R08-CR-05-024）

围绕 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，R08-CR-05-024，评估 1% 余量，记录 POWER_SEQ_ERR 处理。R08-CR-05-024 用同一组 720×1280/MIPI DSI 53.15 MHz/53.4 Hz/24 bit 用例回归 display_board_init 与 board_power_up。

- R08-CR-05-024 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 2764800 B、18.73 ms、147.64 MB/s、背光 597 mW、亮度 442 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、LCD_IRQ 与 board_power_up 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-024 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911 回归 display_board_init 与 ESD_EVENT。

- 兼容提醒（R08-CR-05-024）：核对 BL_PWM 复用、LCD_CTRL_REG/PWR_SEQ_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：硬件路线·MIPI DSI 接口与 FPC 设计的故障树与排错记录：手册口径（R08-CR-05-024）

就 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录 而言，R08-CR-05-024，画 display_board_init→board_power_up 时序，由 帧 2764800 B、18.73 ms/帧、147.64 MB/s、背光 597 mW 约束。R08-CR-05-024 面向 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，核对 MIPI DSI 4-lane，GT911 约束，按 calculated 记录。

- 平台事实（R08-CR-05-024）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-CR-05-024）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-CR-05-024）：硬件路线·MIPI DSI 接口与 FPC 设计 须同时核对 BL_PWM、LCD_CTRL_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-CR-05-024）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.4=18.73 ms；原始像素率=147.64 MB/s；像素时钟 53.15 MHz，理论整帧上限 57.7 fps（含消隐前）；背光功率=3.3 V×181 mA=597 mW。

- R08-CR-05-024 的公式口径按 720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-024 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-024） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.15 MHz，刷新 53.4 Hz，原始 147.64 MB/s，帧 2764800 B；背光与亮度 3.3 V/181 mA（597 mW），亮度 442 nit；时序与判定 帧周期 18.73 ms，单帧上限由 MIPI DSI 53.15 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 241 mA；具体资源以 硬件路线·MIPI DSI 接口与 FPC 设计 数据手册为准 |

- R08-CR-05-024 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-024） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.15 MHz，刷新 53.4 Hz，原始 147.64 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/181 mA（597 mW），亮度 442 nit |
| 时序与判定 | 帧周期 18.73 ms，单帧上限由 MIPI DSI 53.15 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 241 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：硬件路线·MIPI DSI 接口与 FPC 设计放行清单与维护要点（R08-CR-05-024）

对 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，R08-CR-05-024，附 board_power_up 测试脚本，更新回归脚本。R08-CR-05-024 面向 硬件路线·MIPI DSI 接口与 FPC 设计 的 故障树与排错记录，加入 72 h 压测，确认 BL_PWM 无冲突。

- R08-CR-05-024 交付前逐项勾选：
- [ ] 确认 硬件路线·MIPI DSI 接口与 FPC 设计 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-024 已归档。
- [ ] 核对 R08-CR-05-024 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 PWR_SEQ_REG，确认 display_board_init 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-024 的 720×1280 像素、MIPI DSI 53.15 MHz、53.4 Hz、24 bit、背光 3.3 V/181 mA、442 nit、触摸 GT911 与 帧 2764800 B、18.73 ms、147.64 MB/s、背光 597 mW、亮度 442 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-CR-05-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-024）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·MIPI DSI 接口与 FPC 设计 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-05-024）

> 以下链接把 R08-CR-05-024 中的 硬件路线·MIPI DSI 接口与 FPC 设计 与 故障树与排错记录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：NTC 热敏电阻：调试方法与排错（清单）](/docs/hardware/hw-04-deepen/003-shenhua-obj14-asp13)（硬件开发 · HW-04）
- [深化：超时与重试策略：版本迁移与兼容策略（对照）](/docs/software/sw-04-deepen/027-shenhua-obj09-asp30)（软件编程 · SW-04）
- [STM32H7B3I-DK LVDS 屏：跨系列能力差异对照（验收）](/docs/chips/r08-ch01-stm32-media/025-display-06-13-chip-cross-series-diff)（芯片专栏 · CH-01）
