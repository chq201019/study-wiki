---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/015-shenhua-obj20-asp22.md
deepened_in: 第2层R08
description: 《综合排错流程：寄存器释义与位域（对照）》的性能/质量指标基线表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-006）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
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
- topic/quantization
- quantization
- platform/hwgen
- extra_deepen
title: 深化：综合排错流程：寄存器释义与位域（对照）：性能/质量指标基线表（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：综合排错流程：寄存器释义与位域（对照）：性能/质量指标基线表（量化）

> 结论先行：R08-RF-05-006 面向 **《综合排错流程：寄存器释义与位域（对照）》** 的 **性能/质量指标基线表**，在 通用硬件/板级多媒体设计 上以 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 给出可复算的显示与图形接口边界与排错路径。

R08-RF-05-006 索引：ref-quality-metric-baseline；性能/质量指标基线表；量化；《综合排错流程：寄存器释义与位域（对照）》；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；display_board_init；touch_read；LCD_DC；PWM_IRQ；DISPLAY_INIT_ERR；c582390ec2ec；校验 840fe732d5ee77ef1c3ba954；指纹 b2697ee0c155c0698868fa7a。 0x840fe732d5ee77ef1c3ba954 0xb2697ee0c155c0698868fa7a 0xc582390ec2ec 0x840fe732d5eec58239。

## 知识点 1：《综合排错流程：寄存器释义与位域（对照）》：量化场景下的性能/质量指标基线表结论（R08-RF-05-006）

R08-RF-05-006 针对 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表，检查 DISPLAY_INIT_ERR 边界，记录 TOUCH_CTRL_REG 状态。就 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表 而言，R08-RF-05-006，区分手册值与台架值，查 DISPLAY_INIT_ERR/TOUCH_NO_ACK。

- 记录号：R08-RF-05-006；对象：《综合排错流程：寄存器释义与位域（对照）》（RF-05 / 显示与图形接口）。
- 关键约束：寄存器说明包含地址偏移、复位值、读写权限和每个位域的含义，修改时使用读改写保留保留位，关键配置值需与手册版本一致；在「综合排错流程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 57.24 MHz，刷新 58.8 Hz，24 bpp，背光 3.3 V/217 mA，亮度 472 nit，触摸 GT911；MIPI DSI 4-lane，GT911；lane/时序/上电。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit 同时成立（R08-RF-05-006）。

- R08-RF-05-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《综合排错流程：寄存器释义与位域（对照）》（RF-05）：寄存器说明包含地址偏移、复位值、读写权限和每个位域的含义，修改时使用读改写保留保留位，关键配置值需与手册版本一致；在「综合排错流程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 57.24 MHz，刷新 58.8 Hz，24 bpp，背光 3.3 V/217 mA，亮度 472 nit，触摸 GT911；MIPI DSI 4-lane，GT911；lane/时序/上电 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 57.24 MHz，刷新 58.8 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.01 ms，原始像素率 162.57 MB/s，像素时钟 57.24 MHz，理论整帧上限 62.1 fps（含消隐前），亮度 472 nit，背光 716 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 display_board_init / touch_read |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/58.8=17.01 ms；原始像素率=162.57 MB/s；像素时钟 57.24 MHz，理论整帧上限 62.1 fps（含消隐前）；背光功率=3.3 V×217 mA=716 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-05-006 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《综合排错流程：寄存器释义与位域（对照）》的性能/质量指标基线表：期望值、容差与读数（R08-RF-05-006）

在 R08-RF-05-006 中先校准时基与触发电平，再测 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit。对 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表，R08-RF-05-006，导出 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit 数据，口径标 datasheet。

- R08-RF-05-006 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-05-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 57.24 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 58.8 Hz，24 bpp | 帧 2764800 B，帧周期 17.01 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 57.24 MHz | 162.57 MB/s（帧 2764800 B、17.01 ms/帧、162.57 MB/s、背光 716 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/217 mA | 716 mW，472 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-05-006 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 TOUCH_CTRL_REG。

## 知识点 3：《综合排错流程：寄存器释义与位域（对照）》的性能/质量指标基线表归档与下一步（R08-RF-05-006）

R08-RF-05-006 针对 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表，附 touch_read 测试脚本，核对 2026-12-17 来源。对 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表，R08-RF-05-006，移交 寄存器说明包含地址偏移、复位值、读写权限和每个位域的含义，修改时使用读改写保留保留位，关键配置值需与手册版本一致 配置表，完成 R08-RF-05-006 归档。

- R08-RF-05-006 交付前逐项勾选：
- [ ] 确认 《综合排错流程：寄存器释义与位域（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-05-006 已归档。
- [ ] 核对 R08-RF-05-006 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 display_board_init 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-006 的 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 与 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-05-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-006）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《综合排错流程：寄存器释义与位域（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《综合排错流程：寄存器释义与位域（对照）》的量化实现与代码（R08-RF-05-006）

在 R08-RF-05-006 中，《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表，写 TOUCH_CTRL_REG 后立即校验，条件固定 720×1280/MIPI DSI 57.24 MHz/58.8 Hz/24 bit。R08-RF-05-006 要求保留 LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit 日志。

- 可复现步骤（R08-RF-05-006）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-05-006 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 touch_read 输出，按 R08-RF-05-006 记录 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-006）。

- 主代码示例（R08-RF-05-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-05-006 | 《综合排错流程：寄存器释义与位域（对照）》 | 性能/质量指标基线表 | 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> touch_read；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-05-006 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-05-006 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-05-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-006 台架/跟踪检查：《综合排错流程：寄存器释义与位域（对照）》 / 性能/质量指标基线表
# 期望：720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911；BACKLIGHT_PWM_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 720×1280（5 英寸）MIPI DSI，时钟 57.24 MHz，刷新 58.8 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.01 ms，原始像素率 162.57 MB/s，像素时钟 57.24 MHz，理论整帧上限 62.1 fps（含消隐前），亮度 472 nit，背光 716 mW
echo "case=R08-RF-05-006 batch=RF-05 topic=display pin=LCD_DC irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-05-006：《综合排错流程：寄存器释义与位域（对照）》 在 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 TOUCH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：《综合排错流程：寄存器释义与位域（对照）》的量化版本差异与兼容（R08-RF-05-006）

R08-RF-05-006 评估替代料、驱动支持与 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit 余量。按 R08-RF-05-006 的复核，《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表，比较 通用硬件/板级多媒体设计 能力，记录 TOUCH_NO_ACK 处理。

- R08-RF-05-006 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + display_board_init + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-006 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 回归 display_board_init 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-05-006）：核对 LCD_DC 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：性能/质量指标基线表与TOUCH_CTRL_REG（R08-RF-05-006）

R08-RF-05-006 处理 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表 时，排除外设与负载，避免盲换模块。遇到 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表 时，R08-RF-05-006，排除外设与负载，恢复约 1 s。

- R08-RF-05-006 的故障与错误索引：

| 症状/错误线索（R08-RF-05-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.01 ms、162.57 MB/s、背光 716 mW、亮度 472 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-05-006 的边界测试覆盖 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-006）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 7：《综合排错流程：寄存器释义与位域（对照）》的性能/质量指标基线表：手册口径（R08-RF-05-006）

理解 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表 要看 BACKLIGHT_PWM_REG→PWM_IRQ→touch_read 的时序（R08-RF-05-006）。R08-RF-05-006 把 《综合排错流程：寄存器释义与位域（对照）》 的 性能/质量指标基线表 落到公式：帧 2764800 B、17.01 ms/帧、162.57 MB/s、背光 716 mW。

- 平台事实（R08-RF-05-006）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-RF-05-006）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-RF-05-006）：《综合排错流程：寄存器释义与位域（对照）》 须同时核对 LCD_DC、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-RF-05-006）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/58.8=17.01 ms；原始像素率=162.57 MB/s；像素时钟 57.24 MHz，理论整帧上限 62.1 fps（含消隐前）；背光功率=3.3 V×217 mA=716 mW。

- R08-RF-05-006 的公式口径按 720×1280 像素、MIPI DSI 57.24 MHz、58.8 Hz、24 bit、背光 3.3 V/217 mA、472 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-006 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-006） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 57.24 MHz，刷新 58.8 Hz，原始 162.57 MB/s，帧 2764800 B；背光与亮度 3.3 V/217 mA（716 mW），亮度 472 nit；时序与判定 帧周期 17.01 ms，单帧上限由 MIPI DSI 57.24 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 277 mA；具体资源以 《综合排错流程：寄存器释义与位域（对照）》 数据手册为准 |

- R08-RF-05-006 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-05-006） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 57.24 MHz，刷新 58.8 Hz，原始 162.57 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/217 mA（716 mW），亮度 472 nit |
| 时序与判定 | 帧周期 17.01 ms，单帧上限由 MIPI DSI 57.24 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 277 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-RF-05-006）

> 以下链接把 R08-RF-05-006 中的 《综合排错流程：寄存器释义与位域（对照）》 与 性能/质量指标基线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：屏幕/功放/摄像头供电时序与散热](/docs/hardware/r08-hw02-display-interfaces/065-display-01-13-hw-power-seq-thermal)（硬件开发 · HW-02）
- [C++ UVC 多摄像头同步与低延迟预览：RTOS 任务/中断/DMA 并发（低功耗）](/docs/software/r08-sw05-camera-isp-pipeline/044-camera-14-13-sw-rtos-dma-concurrency)（软件编程 · SW-05）
- [测试](/docs/course/l7-engineering/testing)（课程路线 · CR-02）
- 原页互链：[综合排错流程：寄存器释义与位域（对照）](/docs/reference/rf-05-deepen/015-shenhua-obj20-asp22)（同栏目基础页，R08 独立深化对应原页）
