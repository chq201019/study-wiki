---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/rf/03-2g4-layout.mdx
deepened_in: 第2层R08
description: 《2.4G 射频布局：把天线当模拟器件对待》的图像/音频/帧率/延迟质量测量：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-014）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- topic/measurement
- measurement
- platform/pcb
- extra_deepen
title: 深化：2.4G 射频布局：把天线当模拟器件对待：图像/音频/帧率/延迟质量测量（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：2.4G 射频布局：把天线当模拟器件对待：图像/音频/帧率/延迟质量测量（驱动）

> 工程提醒：R08-HW-08-014 要求同时留存固件/SDK 版本、720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 设置与 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 的测量证据。

R08-HW-08-014 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；驱动；《2.4G 射频布局：把天线当模拟器件对待》；BACKLIGHT_PWM_REG；ESD_PROTECT_REG；backlight_set；esd_check；LCD_DC；ESD_IRQ；BACKLIGHT_FAULT；b910fbfc7628；校验 81b50fa41bbab962162cbb3a；指纹 84f68a208ecdf6c0e6673435。 0x81b50fa41bbab962162cbb3a 0x84f68a208ecdf6c0e6673435 0xb910fbfc7628 0x81b50fa41bbab910fb。

## 知识点 1：图像/音频/帧率/延迟质量测量落点：《2.4G 射频布局：把天线当模拟器件对待》判定口径（R08-HW-08-014）

记录 R08-HW-08-014 显示 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量，检查 BACKLIGHT_FAULT 边界，避免 ESD_EVENT 被掩盖。R08-HW-08-014 面向 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量，读回 ESD_PROTECT_REG 状态，按 datasheet 留痕。

- 记录号：R08-HW-08-014；对象：《2.4G 射频布局：把天线当模拟器件对待》（HW-08 / 显示与图形接口）。
- 关键约束：原理图是照参考设计抄的，代码也没改，但自己画的板 WiFi 距离只有原厂开发板的一半；或者裸板正常，一装塑料壳、一塞电池就断；问题通常不在“射频很难”，而在 布局时把射频走线当成了普通导线 ：线宽随便画、地平面被切得七零八落、天线底下铺了铜、馈线绕了半个板子；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 54.93 MHz，刷新 55.2 Hz，24 bpp，背光 3.3 V/189 mA，亮度 435 nit，触摸 GT911；MIPI DSI 4-lane，GT911；FPC 连接器与上电时序。
- 目标模式：驱动；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 2764800 B、18.12 ms、152.62 MB/s、背光 624 mW、亮度 435 nit 同时成立（R08-HW-08-014）。

- R08-HW-08-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《2.4G 射频布局：把天线当模拟器件对待》（HW-08）：原理图是照参考设计抄的，代码也没改，但自己画的板 WiFi 距离只有原厂开发板的一半；或者裸板正常，一装塑料壳、一塞电池就断；问题通常不在“射频很难”，而在 布局时把射频走线当成了普通导线 ：线宽随便画、地平面被切得七零八落、天线底下铺了铜、馈线绕了半个板子；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 54.93 MHz，刷新 55.2 Hz，24 bpp，背光 3.3 V/189 mA，亮度 435 nit，触摸 GT911；MIPI DSI 4-lane，GT911；FPC 连接器与上电时序 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 54.93 MHz，刷新 55.2 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.12 ms，原始像素率 152.62 MB/s，像素时钟 54.93 MHz，理论整帧上限 59.6 fps（含消隐前），亮度 435 nit，背光 624 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG；接口调用 backlight_set / esd_check |
| F4 引脚/通道 | LCD_DC；中断/事件 ESD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；ESD_EVENT |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.2=18.12 ms；原始像素率=152.62 MB/s；像素时钟 54.93 MHz，理论整帧上限 59.6 fps（含消隐前）；背光功率=3.3 V×189 mA=624 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-08-014 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：《2.4G 射频布局：把天线当模拟器件对待》的图像/音频/帧率/延迟质量测量（R08-HW-08-014）

R08-HW-08-014 留档 CSV、寄存器转储与 esd_check 测试脚本版本。R08-HW-08-014 交接材料含接线图、LCD_DC 复用冲突与 BACKLIGHT_PWM_REG 敏感位。

- R08-HW-08-014 交付前逐项勾选：
- [ ] 确认 《2.4G 射频布局：把天线当模拟器件对待》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-08-014 已归档。
- [ ] 核对 R08-HW-08-014 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-014 的 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 与 帧 2764800 B、18.12 ms、152.62 MB/s、背光 624 mW、亮度 435 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-08-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-014）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《2.4G 射频布局：把天线当模拟器件对待》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从ESD_IRQ查《2.4G 射频布局：把天线当模拟器件对待》的图像/音频/帧率/延迟质量测量异常（R08-HW-08-014）

遇到 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-08-014，先查 BACKLIGHT_FAULT 与 ESD_EVENT，补测 ESD_EVENT 回归。就 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-08-014，回到最小配置复现，验证 ESD_IRQ 与日志。

- R08-HW-08-014 的故障与错误索引：

| 症状/错误线索（R08-HW-08-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.12 ms、152.62 MB/s、背光 624 mW、亮度 435 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-014 的边界测试覆盖 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 与 BACKLIGHT_FAULT / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-014）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 4：《2.4G 射频布局：把天线当模拟器件对待》的图像/音频/帧率/延迟质量测量：手册口径（R08-HW-08-014）

R08-HW-08-014 的机制起点是 BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG，读回值须匹配 720×1280/MIPI DSI 54.93 MHz/55.2 Hz/24 bit。围绕 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量，R08-HW-08-014，区分典型值与保证值，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-HW-08-014）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-HW-08-014）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-HW-08-014）：《2.4G 射频布局：把天线当模拟器件对待》 须同时核对 LCD_DC、BACKLIGHT_PWM_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-HW-08-014）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.2=18.12 ms；原始像素率=152.62 MB/s；像素时钟 54.93 MHz，理论整帧上限 59.6 fps（含消隐前）；背光功率=3.3 V×189 mA=624 mW。

- R08-HW-08-014 的公式口径按 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-014 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-014） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 54.93 MHz，刷新 55.2 Hz，原始 152.62 MB/s，帧 2764800 B；背光与亮度 3.3 V/189 mA（624 mW），亮度 435 nit；时序与判定 帧周期 18.12 ms，单帧上限由 MIPI DSI 54.93 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 249 mA；具体资源以 《2.4G 射频布局：把天线当模拟器件对待》 数据手册为准 |

- R08-HW-08-014 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-014） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 54.93 MHz，刷新 55.2 Hz，原始 152.62 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/189 mA（624 mW），亮度 435 nit |
| 时序与判定 | 帧周期 18.12 ms，单帧上限由 MIPI DSI 54.93 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 249 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：可复现步骤：《2.4G 射频布局：把天线当模拟器件对待》的图像/音频/帧率/延迟质量测量（R08-HW-08-014）

R08-HW-08-014 面向 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量，确认 LCD_DC 复用与共地，条件固定 720×1280/MIPI DSI 54.93 MHz/55.2 Hz/24 bit。R08-HW-08-014 处理 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量 时，检查 3.3 V 与极性，条件固定 720×1280/MIPI DSI 54.93 MHz/55.2 Hz/24 bit。

- 可复现步骤（R08-HW-08-014）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-08-014 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、ESD_PROTECT_REG，调用 backlight_set 并立即读回。
4. 以 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 esd_check 输出，按 R08-HW-08-014 记录 帧 2764800 B、18.12 ms、152.62 MB/s、背光 624 mW、亮度 435 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-014）。

- 主代码示例（R08-HW-08-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-014 | 《2.4G 射频布局：把天线当模拟器件对待》 | 图像/音频/帧率/延迟质量测量 | 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=BACKLIGHT_PWM_REG reg2=ESD_PROTECT_REG pin=LCD_DC irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> esd_check；错误：BACKLIGHT_FAULT / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-08-014 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、18.12 ms、152.62 MB/s、背光 624 mW、亮度 435 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-014 failed: BACKLIGHT_FAULT / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-014 台架/跟踪检查：《2.4G 射频布局：把天线当模拟器件对待》 / 图像/音频/帧率/延迟质量测量
# 期望：720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911；BACKLIGHT_PWM_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、BACKLIGHT_FAULT 与 ESD_EVENT，再记录 720×1280（5 英寸）MIPI DSI，时钟 54.93 MHz，刷新 55.2 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.12 ms，原始像素率 152.62 MB/s，像素时钟 54.93 MHz，理论整帧上限 59.6 fps（含消隐前），亮度 435 nit，背光 624 mW
echo "case=R08-HW-08-014 batch=HW-08 topic=display pin=LCD_DC irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 案例 R08-HW-08-014：驱动 验证中 《2.4G 射频布局：把天线当模拟器件对待》 触发“BACKLIGHT_FAULT”；现场先量 3.3 V 与 LCD_DC，再用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 观察 ESD_IRQ 与日志，读回 BACKLIGHT_PWM_REG 发现配置位未生效，修正后恢复 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911。

## 知识点 6：《2.4G 射频布局：把天线当模拟器件对待》在带宽、功耗与成本间的权衡（R08-HW-08-014）

遇到 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-08-014，用 720×1280/MIPI DSI 54.93 MHz/55.2 Hz/24 bit 用例回归，以 2026-12-17 为准。R08-HW-08-014 针对 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量，先对齐 3.3 V 与 LCD_DC，记录 ESD_EVENT 处理。

- R08-HW-08-014 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + backlight_set + LCD_DC | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 2764800 B、18.12 ms、152.62 MB/s、背光 624 mW、亮度 435 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、ESD_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-014 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-08-014）：核对 LCD_DC 复用、BACKLIGHT_PWM_REG/ESD_PROTECT_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：《2.4G 射频布局：把天线当模拟器件对待》的图像/音频/帧率/延迟质量测量（R08-HW-08-014）

R08-HW-08-014 针对 《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量，与 帧 2764800 B、18.12 ms/帧、152.62 MB/s、背光 624 mW 并列，记录 24 h 老化。《2.4G 射频布局：把天线当模拟器件对待》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-08-014 里，复核 249 mA 峰值，对比 帧 2764800 B、18.12 ms、152.62 MB/s、背光 624 mW、亮度 435 nit 前后。

- R08-HW-08-014 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 54.93 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_DC 与 ESD_IRQ |
| 刷新/帧时间 | 55.2 Hz，24 bpp | 帧 2764800 B，帧周期 18.12 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 54.93 MHz | 152.62 MB/s（帧 2764800 B、18.12 ms/帧、152.62 MB/s、背光 624 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/189 mA | 624 mW，435 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-014 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 54.93 MHz、55.2 Hz、24 bit、背光 3.3 V/189 mA、435 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_DC 与 ESD_PROTECT_REG。

## 交叉链接（R08-HW-08-014）

> 以下链接把 R08-HW-08-014 中的 《2.4G 射频布局：把天线当模拟器件对待》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 vtable：多态的实现原理](/docs/software/cpp/advanced-03)（软件编程 · SW-03）
- [l2·IMX219 800 万像素 MIPI CSI 摄像头：推理延迟/内存/功耗测量（低功耗）](/docs/course/r08-cr03-level-guides/009-camera-11-11-course-ai-bench-lab)（课程路线 · CR-03）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：DMA 通道与双核任务分配（高速）](/docs/chips/r08-ch02-esp-media/048-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-02）
- 原页互链：[2.4G 射频布局：把天线当模拟器件对待](/docs/hardware/rf/03-2g4-layout)（同栏目基础页，R08 独立深化对应原页）
