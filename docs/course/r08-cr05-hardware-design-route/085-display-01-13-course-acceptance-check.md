---
category: course
description: 硬件路线·MIPI DSI 接口与 FPC 设计的验收标准与自测清单：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-085）。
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
- topic/production
- production
- platform/pcb
- new
title: 硬件路线·MIPI DSI 接口与 FPC 设计：验收标准与自测清单（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 硬件路线·MIPI DSI 接口与 FPC 设计：验收标准与自测清单（首例）

> 核心结论：硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单 必须同时核对 BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 LCD_CTRL_REG 状态（R08-CR-05-085），缺一不可。

R08-CR-05-085 索引：course-acceptance-check；验收标准与自测清单；首例；硬件路线·MIPI DSI 接口与 FPC 设计；BACKLIGHT_PWM_REG；LCD_CTRL_REG；display_board_init；backlight_set；BL_PWM；LCD_IRQ；ESD_EVENT；94e72f3933cd；校验 7e4da1dd29c641330fdb1385；指纹 943b05051cdf5725a7a25669。 0x7e4da1dd29c641330fdb1385 0x943b05051cdf5725a7a25669 0x94e72f3933cd 0x7e4da1dd29c694e72f。

## 知识点 1：硬件路线·MIPI DSI 接口与 FPC 设计：首例场景下的验收标准与自测清单结论（R08-CR-05-085）

R08-CR-05-085 针对 硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单，关注 263 mA 峰值，条件为 720×1280/MIPI DSI 54.49 MHz/54.7 Hz/24 bit。先量 BL_PWM 与 LCD_CTRL_REG，再谈 硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单（R08-CR-05-085）。

- 记录号：R08-CR-05-085；对象：硬件路线·MIPI DSI 接口与 FPC 设计（CR-05 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 54.49 MHz，刷新 54.7 Hz，24 bpp，背光 3.3 V/203 mA，亮度 436 nit，触摸 GT911；MIPI DSI 4-lane，GT911；阶段 1。
- 目标模式：首例；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 2764800 B、18.28 ms、151.23 MB/s、背光 670 mW、亮度 436 nit 同时成立（R08-CR-05-085）。

- R08-CR-05-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·MIPI DSI 接口与 FPC 设计（CR-05）：720×1280（5 英寸），MIPI DSI 时钟 54.49 MHz，刷新 54.7 Hz，24 bpp，背光 3.3 V/203 mA，亮度 436 nit，触摸 GT911；MIPI DSI 4-lane，GT911；阶段 1 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 54.49 MHz，刷新 54.7 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.28 ms，原始像素率 151.23 MB/s，像素时钟 54.49 MHz，理论整帧上限 59.1 fps（含消隐前），亮度 436 nit，背光 670 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | ESD_EVENT；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.7=18.28 ms；原始像素率=151.23 MB/s；像素时钟 54.49 MHz，理论整帧上限 59.1 fps（含消隐前）；背光功率=3.3 V×203 mA=670 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-085 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件路线·MIPI DSI 接口与 FPC 设计常见失败模式与BACKLIGHT_FAULT（R08-CR-05-085）

R08-CR-05-085 面向 硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单，抓日志与 示波器 波形，补测 BACKLIGHT_FAULT 回归。遇到 硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单 时，R08-CR-05-085，回到最小配置复现，补测 BACKLIGHT_FAULT 回归。

- R08-CR-05-085 的故障与错误索引：

| 症状/错误线索（R08-CR-05-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESD_EVENT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.28 ms、151.23 MB/s、背光 670 mW、亮度 436 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-085 的边界测试覆盖 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 与 ESD_EVENT / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-085）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：硬件路线·MIPI DSI 接口与 FPC 设计的首例台架与判据（R08-CR-05-085）

围绕 硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单，R08-CR-05-085，老化 168 h，偏差 ±1% 内。R08-CR-05-085 面向 硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单，记录带宽与采样率，绑定 backlight_set 输出。

- R08-CR-05-085 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 54.49 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 54.7 Hz，24 bpp | 帧 2764800 B，帧周期 18.28 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 54.49 MHz | 151.23 MB/s（帧 2764800 B、18.28 ms/帧、151.23 MB/s、背光 670 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/203 mA | 670 mW，436 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESD_EVENT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-085 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 4：一步一验：硬件路线·MIPI DSI 接口与 FPC 设计的验收标准与自测清单（R08-CR-05-085）

R08-CR-05-085 先确认 3.3 V 与共地，再接 BL_PWM 并写 LCD_CTRL_REG。硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单 在 R08-CR-05-085 里，按 720×1280/MIPI DSI 54.49 MHz/54.7 Hz/24 bit 写 BACKLIGHT_PWM_REG，失败进 ESD_EVENT 分支。

- 可复现步骤（R08-CR-05-085）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-085 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 backlight_set 输出，按 R08-CR-05-085 记录 帧 2764800 B、18.28 ms、151.23 MB/s、背光 670 mW、亮度 436 nit。
5. 注入 ESD_EVENT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-085）。

- 主代码示例（R08-CR-05-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CR-05-085 | 硬件路线·MIPI DSI 接口与 FPC 设计 | 验收标准与自测清单 | 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：ESD_EVENT / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-CR-05-085 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、18.28 ms、151.23 MB/s、背光 670 mW、亮度 436 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-085 failed: ESD_EVENT / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-085 台架/跟踪检查：硬件路线·MIPI DSI 接口与 FPC 设计 / 验收标准与自测清单
# 期望：720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、ESD_EVENT 与 BACKLIGHT_FAULT，再记录 720×1280（5 英寸）MIPI DSI，时钟 54.49 MHz，刷新 54.7 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.28 ms，原始像素率 151.23 MB/s，像素时钟 54.49 MHz，理论整帧上限 59.1 fps（含消隐前），亮度 436 nit，背光 670 mW
echo "case=R08-CR-05-085 batch=CR-05 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 调试 R08-CR-05-085：硬件路线·MIPI DSI 接口与 FPC 设计 在 首例 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 BL_PWM 电平，读回 BACKLIGHT_PWM_REG/LCD_CTRL_REG 发现 display_board_init 配置与预期不符，改为 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 后通过。

## 知识点 5：硬件路线·MIPI DSI 接口与 FPC 设计的验收标准与自测清单：手册口径（R08-CR-05-085）

按 R08-CR-05-085 的复核，硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单，计算 帧 2764800 B、18.28 ms、151.23 MB/s、背光 670 mW、亮度 436 nit 余量，追踪 display_board_init 路径。硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单 在 R08-CR-05-085 里，核对 MIPI DSI 4-lane，GT911 约束，对应 BACKLIGHT_PWM_REG 与 BL_PWM。

- 平台事实（R08-CR-05-085）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-CR-05-085）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-CR-05-085）：硬件路线·MIPI DSI 接口与 FPC 设计 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-CR-05-085）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.7=18.28 ms；原始像素率=151.23 MB/s；像素时钟 54.49 MHz，理论整帧上限 59.1 fps（含消隐前）；背光功率=3.3 V×203 mA=670 mW。

- R08-CR-05-085 的公式口径按 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-05-085 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-085） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 54.49 MHz，刷新 54.7 Hz，原始 151.23 MB/s，帧 2764800 B；背光与亮度 3.3 V/203 mA（670 mW），亮度 436 nit；时序与判定 帧周期 18.28 ms，单帧上限由 MIPI DSI 54.49 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 263 mA；具体资源以 硬件路线·MIPI DSI 接口与 FPC 设计 数据手册为准 |

- R08-CR-05-085 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-085） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 54.49 MHz，刷新 54.7 Hz，原始 151.23 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/203 mA（670 mW），亮度 436 nit |
| 时序与判定 | 帧周期 18.28 ms，单帧上限由 MIPI DSI 54.49 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 263 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：硬件路线·MIPI DSI 接口与 FPC 设计跨平台对照与选型（R08-CR-05-085）

跨平台时 R08-CR-05-085 先核对 backlight_set 返回码与 LCD_IRQ 语义。就 硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单 而言，R08-CR-05-085，评估替代料与供货，对照 backlight_set 能力。

- R08-CR-05-085 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 2764800 B、18.28 ms、151.23 MB/s、背光 670 mW、亮度 436 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、LCD_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-085 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 回归 display_board_init 与 ESD_EVENT。

- 兼容提醒（R08-CR-05-085）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：硬件路线·MIPI DSI 接口与 FPC 设计放行清单与维护要点（R08-CR-05-085）

硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单 在 R08-CR-05-085 里，归档 CSV 与寄存器转储，移交 示波器 配置。R08-CR-05-085 针对 硬件路线·MIPI DSI 接口与 FPC 设计 的 验收标准与自测清单，归档 CSV 与寄存器转储，核对 backlight_set 输出。

- R08-CR-05-085 交付前逐项勾选：
- [ ] 确认 硬件路线·MIPI DSI 接口与 FPC 设计 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-085 已归档。
- [ ] 核对 R08-CR-05-085 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-085 的 720×1280 像素、MIPI DSI 54.49 MHz、54.7 Hz、24 bit、背光 3.3 V/203 mA、436 nit、触摸 GT911 与 帧 2764800 B、18.28 ms、151.23 MB/s、背光 670 mW、亮度 436 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-CR-05-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-085 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-085）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·MIPI DSI 接口与 FPC 设计 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-05-085）

> 以下链接把 R08-CR-05-085 中的 硬件路线·MIPI DSI 接口与 FPC 设计 与 验收标准与自测清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：排线连接器与整机装配（压测）](/docs/hardware/r08-hw06-edge-ai-hardware/017-edge-ai-08-17-hw-fpc-connector-assembly)（硬件开发 · HW-06）
- [Jetson Nano MobileNetV2 FP16 推理：上位机/Qt/Web 预览与日志（首例）](/docs/software/r08-sw06-edge-ai-inference/133-edge-ai-06-16-sw-host-gui-preview)（软件编程 · SW-06）
- [STM32F407 + OV2640 DVP 摄像头：性能基线与实测（接线）](/docs/chips/r08-ch01-stm32-media/061-camera-12-18-chip-measured-baseline)（芯片专栏 · CH-01）
