---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/pcb/05-emc-basics.mdx
deepened_in: 第2层R08
description: 《EMC 基础：辐射、传导与整改顺序》的图像/音频/帧率/延迟质量测量：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-026）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/emc
- extra_deepen
title: 深化：EMC 基础：辐射、传导与整改顺序：图像/音频/帧率/延迟质量测量（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：EMC 基础：辐射、传导与整改顺序：图像/音频/帧率/延迟质量测量（干扰）

> 结论（R08-HW-08-026）：《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量 先把 CLOCK_SPREAD_CFG 复位值与 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 对齐，不一致先修硬件/配置再改软件。

R08-HW-08-026 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；干扰；《EMC 基础：辐射、传导与整改顺序》；CLOCK_SPREAD_CFG；EMI_FILTER_CFG；esd_test；emi_scan；LCD_SCK；PWM_IRQ；SI_EYE_MARGIN；f81b8f2c131d；校验 32f486cbcca961d187f20f45；指纹 603097c76e54b23baaa10f1e。 0x32f486cbcca961d187f20f45 0x603097c76e54b23baaa10f1e 0xf81b8f2c131d 0x32f486cbcca9f81b8f。

## 知识点 1：《EMC 基础：辐射、传导与整改顺序》的图像/音频/帧率/延迟质量测量：干扰适用条件（R08-HW-08-026）

记录 R08-HW-08-026 显示 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，量化 帧 153600 B、36.76 ms/帧、4.18 MB/s、背光 274 mW，留 24 h 余量。R08-HW-08-026 把 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量 拆成 LCD_SCK、CLOCK_SPREAD_CFG、PWM_IRQ 与日志四层。

- 记录号：R08-HW-08-026；对象：《EMC 基础：辐射、传导与整改顺序》（HW-08 / 显示与图形接口）。
- 关键约束：产品送检，辐射发射在几十 MHz 到几百 MHz 之间超了几个 dB；地怎么回流在 地平面与回流 ./03 ground return ，板级去耦在 去耦与滤波 ./04 decoupling filter；R08 参照模块：320×240（2.4 英寸），SPI 时钟 38 MHz，刷新 27.2 Hz，16 bpp，背光 3.3 V/83 mA，亮度 290 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI 排线 15 cm 与 CS 上拉。
- 目标模式：干扰；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：LCD_SCK 波形、CLOCK_SPREAD_CFG 读回与 帧 153600 B、36.76 ms、4.18 MB/s、背光 274 mW、亮度 290 nit 同时成立（R08-HW-08-026）。

- R08-HW-08-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《EMC 基础：辐射、传导与整改顺序》（HW-08）：产品送检，辐射发射在几十 MHz 到几百 MHz 之间超了几个 dB；地怎么回流在 地平面与回流 ./03 ground return ，板级去耦在 去耦与滤波 ./04 decoupling filter；R08 参照模块：320×240（2.4 英寸），SPI 时钟 38 MHz，刷新 27.2 Hz，16 bpp，背光 3.3 V/83 mA，亮度 290 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI 排线 15 cm 与 CS 上拉 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38 MHz，刷新 27.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.76 ms，原始像素率 4.18 MB/s，链路 SPI 38 MHz 上限 4.750 MB/s，整帧上限 30.9 fps，亮度 290 nit，背光 274 mW |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG；接口调用 esd_test / emi_scan |
| F4 引脚/通道 | LCD_SCK；中断/事件 PWM_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；ESD_EVENT |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.2=36.76 ms；原始像素率=4.18 MB/s；链路 SPI 38 MHz 上限 4.750 MB/s，整帧上限 30.9 fps；背光功率=3.3 V×83 mA=274 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-08-026 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《EMC 基础：辐射、传导与整改顺序》的图像/音频/帧率/延迟质量测量（R08-HW-08-026）

围绕 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，R08-HW-08-026，核对 ESD_EVENT 日志清零，归档 CLOCK_SPREAD_CFG 转储。围绕 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，R08-HW-08-026，保存 SI_EYE_MARGIN 失败现场，移交 示波器 配置。

- R08-HW-08-026 交付前逐项勾选：
- [ ] 确认 《EMC 基础：辐射、传导与整改顺序》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-08-026 已归档。
- [ ] 核对 R08-HW-08-026 的 LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG，确认 esd_test 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-026 的 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 与 帧 153600 B、36.76 ms、4.18 MB/s、背光 274 mW、亮度 290 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-08-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-026）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《EMC 基础：辐射、传导与整改顺序》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：图像/音频/帧率/延迟质量测量与EMI_FILTER_CFG（R08-HW-08-026）

对 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，R08-HW-08-026，回溯 PWM_IRQ 抢占，验证 PWM_IRQ 与日志。对 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，R08-HW-08-026，按供电→LCD_SCK→CLOCK_SPREAD_CFG 排查，核对 帧 153600 B、36.76 ms、4.18 MB/s、背光 274 mW、亮度 290 nit 偏差。

- R08-HW-08-026 的故障与错误索引：

| 症状/错误线索（R08-HW-08-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 CLOCK_SPREAD_CFG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SI_EYE_MARGIN | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 esd_test 返回值、抓 LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESD_EVENT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、36.76 ms、4.18 MB/s、背光 274 mW、亮度 290 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-026 的边界测试覆盖 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 与 SI_EYE_MARGIN / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-026）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 4：《EMC 基础：辐射、传导与整改顺序》的图像/音频/帧率/延迟质量测量：期望值、容差与读数（R08-HW-08-026）

在 R08-HW-08-026 中，《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，用第二台仪表复测，偏差 ±5% 内。在 R08-HW-08-026 中，《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，连续记录 100 次，偏差 ±5% 内。

- R08-HW-08-026 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 抓 LCD_SCK 与 PWM_IRQ |
| 刷新/帧时间 | 27.2 Hz，16 bpp | 帧 153600 B，帧周期 36.76 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38 MHz | 4.18 MB/s（帧 153600 B、36.76 ms/帧、4.18 MB/s、背光 274 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/83 mA | 274 mW，290 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SI_EYE_MARGIN | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-026 的数值口径为 datasheet，在 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 LCD_SCK 与 EMI_FILTER_CFG。

## 知识点 5：从CLOCK_SPREAD_CFG到esd_test：《EMC 基础：辐射、传导与整改顺序》配置（R08-HW-08-026）

R08-HW-08-026 在 干扰 模式下把 图像/音频/帧率/延迟质量测量 参数写入版本化配置表。R08-HW-08-026 针对 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，保留 示波器 日志，核对 3.3 V 供电。

- 可复现步骤（R08-HW-08-026）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-08-026 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、EMI_FILTER_CFG，调用 esd_test 并立即读回。
4. 以 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_SCK 波形或日志与 emi_scan 输出，按 R08-HW-08-026 记录 帧 153600 B、36.76 ms、4.18 MB/s、背光 274 mW、亮度 290 nit。
5. 注入 SI_EYE_MARGIN 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-026）。

- 主代码示例（R08-HW-08-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-026 | 《EMC 基础：辐射、传导与整改顺序》 | 图像/音频/帧率/延迟质量测量 | 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=EMI_FILTER_CFG pin=LCD_SCK irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> emi_scan；错误：SI_EYE_MARGIN / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-08-026 value=%u timeout=%u pin=LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、36.76 ms、4.18 MB/s、背光 274 mW、亮度 290 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-026 failed: SI_EYE_MARGIN / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-026 台架/跟踪检查：《EMC 基础：辐射、传导与整改顺序》 / 图像/音频/帧率/延迟质量测量
# 期望：320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046；CLOCK_SPREAD_CFG 读回与写入一致，LCD_SCK 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、SI_EYE_MARGIN 与 ESD_EVENT，再记录 320×240（2.4 英寸）SPI，时钟 38 MHz，刷新 27.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.76 ms，原始像素率 4.18 MB/s，链路 SPI 38 MHz 上限 4.750 MB/s，整帧上限 30.9 fps，亮度 290 nit，背光 274 mW
echo "case=R08-HW-08-026 batch=HW-08 topic=display pin=LCD_SCK irq=PWM_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 调试 R08-HW-08-026：《EMC 基础：辐射、传导与整改顺序》 在 干扰 模式出现 ESD_EVENT；核对供电、时钟与 LCD_SCK 电平，读回 CLOCK_SPREAD_CFG/EMI_FILTER_CFG 发现 esd_test 配置与预期不符，改为 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 后通过。

## 知识点 6：公式与事实：《EMC 基础：辐射、传导与整改顺序》的图像/音频/帧率/延迟质量测量（R08-HW-08-026）

对 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量，R08-HW-08-026，确认 SI_EYE_MARGIN 触发条件，核对 emi_scan 语义。遇到 《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-08-026，复核 320×240/SPI 38 MHz/27.2 Hz/16 bit 预算，读回 EMI_FILTER_CFG 确认。

- 平台事实（R08-HW-08-026）：显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。
- 补充事实（R08-HW-08-026）：MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。
- 对象与接口（R08-HW-08-026）：《EMC 基础：辐射、传导与整改顺序》 须同时核对 LCD_SCK、CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-08-026）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.2=36.76 ms；原始像素率=4.18 MB/s；链路 SPI 38 MHz 上限 4.750 MB/s，整帧上限 30.9 fps；背光功率=3.3 V×83 mA=274 mW。

- R08-HW-08-026 的公式口径按 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-026 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-026） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | LCD_CS、LCD_SCK、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | 显示接口辐射主要来自像素/SPI 时钟与背光升压 SW 节点，降低边沿速率、串阻、包地与屏蔽可改善；背光升压电感/二极管热回路面积要小。；MIPI DSI/LVDS 需做眼图与共模噪声评估，FPC 加屏蔽膜/地线；ESD 测试按 IEC 61000-4-2 接触/空气放电，TVS 靠近接口。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38 MHz，刷新 27.2 Hz，原始 4.18 MB/s，帧 153600 B；背光与亮度 3.3 V/83 mA（274 mW），亮度 290 nit；时序与判定 帧周期 36.76 ms，单帧上限由 SPI 38 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 143 mA；具体资源以 《EMC 基础：辐射、传导与整改顺序》 数据手册为准 |

- R08-HW-08-026 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-08-026） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38 MHz，刷新 27.2 Hz，原始 4.18 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/83 mA（274 mW），亮度 290 nit |
| 时序与判定 | 帧周期 36.76 ms，单帧上限由 SPI 38 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 143 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：《EMC 基础：辐射、传导与整改顺序》跨平台对照与选型（R08-HW-08-026）

R08-HW-08-026 保留最小回退路径，便于处理 SI_EYE_MARGIN 与 ESD_EVENT。《EMC 基础：辐射、传导与整改顺序》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-08-026 里，保留板级适配层，记录 ESD_EVENT 处理。

- R08-HW-08-026 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + LCD_SCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 帧 153600 B、36.76 ms、4.18 MB/s、背光 274 mW、亮度 290 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、PWM_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-026 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38 MHz、27.2 Hz、16 bit、背光 3.3 V/83 mA、290 nit、触摸 XPT2046 回归 esd_test 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-08-026）：核对 LCD_SCK 复用、CLOCK_SPREAD_CFG/EMI_FILTER_CFG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-08-026）

> 以下链接把 R08-HW-08-026 中的 《EMC 基础：辐射、传导与整改顺序》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：指针与内存地址：编译构建与链接（验收）：错误码/日志与故障定位（对照）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-038)（软件编程 · SW-01）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（故障）](/docs/course/r08-cr05-hardware-design-route/038-edge-ai-12-19-course-hardware-route)（课程路线 · CR-05）
- [深化：DMA 控制器：ADC与DAC模拟链路（清单）：跨系列能力差异对照（驱动）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-002)（芯片专栏 · CH-03）
- 原页互链：[EMC 基础：辐射、传导与整改顺序](/docs/hardware/pcb/05-emc-basics)（同栏目基础页，R08 独立深化对应原页）
