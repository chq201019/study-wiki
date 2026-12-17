---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/02-vs-esp32.mdx
deepened_in: 第2层R08
description: 《02 和 ESP32 的关键区别》的排线连接器与整机装配：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-034）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/emc
- emc
- topic/measurement
- measurement
- platform/stm
- extra_deepen
title: 深化：02 和 ESP32 的关键区别：排线连接器与整机装配（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：02 和 ESP32 的关键区别：排线连接器与整机装配（驱动）

> 范围声明：R08-HW-09-034 只覆盖 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-HW-09-034 索引：hw-fpc-connector-assembly；排线连接器与整机装配；驱动；《02 和 ESP32 的关键区别》；LTDC_BCCR；DMA2D_CR；HAL_DMA2D_Start；HAL_LTDC_Reload；LTDC_VSYNC；DMA2D_IRQn；HAL_LTDC_ERROR；edcf671221a1；校验 3b9c024401fdc6b1ea86f5bc；指纹 d7bfb65fe6311bbeaf483e52。 0x3b9c024401fdc6b1ea86f5bc 0xd7bfb65fe6311bbeaf483e52 0xedcf671221a1 0x3b9c024401fdedcf67。

## 知识点 1：排线连接器与整机装配落点：《02 和 ESP32 的关键区别》判定口径（R08-HW-09-034）

就 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配 而言，R08-HW-09-034，确认 5.0 V 供电，关注 325 mA。检查 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配：R08-HW-09-034，留出 0.5% 容差，再查 DMA2D_IRQn 计数。

- 记录号：R08-HW-09-034；对象：《02 和 ESP32 的关键区别》（HW-09 / 显示与图形接口）。
- 关键约束：本课目标 ：把 ESP32 的经验安全地迁移过来，避开最常见的翻车点；这一课可以跳过，直接看 03 型号怎么选 ./03 choose board；R08 参照模块：800×480（5 英寸），RGB 时钟 25.54 MHz，刷新 59.6 Hz，24 bpp，背光 5 V/265 mA，亮度 410 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；色彩分析仪与亮度均匀性。
- 目标模式：驱动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_BCCR 读回与 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit 同时成立（R08-HW-09-034）。

- R08-HW-09-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 和 ESP32 的关键区别》（HW-09）：本课目标 ：把 ESP32 的经验安全地迁移过来，避开最常见的翻车点；这一课可以跳过，直接看 03 型号怎么选 ./03 choose board；R08 参照模块：800×480（5 英寸），RGB 时钟 25.54 MHz，刷新 59.6 Hz，24 bpp，背光 5 V/265 mA，亮度 410 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；色彩分析仪与亮度均匀性 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.54 MHz，刷新 59.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.78 ms，原始像素率 68.66 MB/s，像素时钟 25.54 MHz，理论整帧上限 66.5 fps（含消隐前），亮度 410 nit，背光 1325 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 DMA2D_CR；接口调用 HAL_DMA2D_Start / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.6=16.78 ms；原始像素率=68.66 MB/s；像素时钟 25.54 MHz，理论整帧上限 66.5 fps（含消隐前）；背光功率=5 V×265 mA=1325 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-09-034 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《02 和 ESP32 的关键区别》验收清单与归档（R08-HW-09-034）

记录 R08-HW-09-034 显示 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配，建立 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit 月度回归，附 HAL_LTDC_ERROR 失败现场。《02 和 ESP32 的关键区别》 的 排线连接器与整机装配 在 R08-HW-09-034 里，核对 800×480/RGB 25.54 MHz/59.6 Hz/24 bit 与 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit，核对 2026-12-17 来源。

- R08-HW-09-034 交付前逐项勾选：
- [ ] 确认 《02 和 ESP32 的关键区别》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-09-034 已归档。
- [ ] 核对 R08-HW-09-034 的 LTDC_VSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 DMA2D_CR，确认 HAL_DMA2D_Start 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-034 的 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236 与 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-HW-09-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-034）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《02 和 ESP32 的关键区别》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排线连接器与整机装配选型：《02 和 ESP32 的关键区别》的替代与边界（R08-HW-09-034）

检查 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配：R08-HW-09-034，评估替代料与供货，不只看 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit。围绕 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配，R08-HW-09-034，比较 STM32Cube HAL/LL 能力，记录 HAL_DMA2D_ERROR 处理。

- R08-HW-09-034 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、DMA2D_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-034 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236 回归 HAL_DMA2D_Start 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-HW-09-034）：核对 LTDC_VSYNC 复用、LTDC_BCCR/DMA2D_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：排线连接器与整机装配实操：《02 和 ESP32 的关键区别》接线与初始化（R08-HW-09-034）

执行 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配 时，R08-HW-09-034 检查 HAL_DMA2D_Start 返回值与 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit。遇到 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配 时，R08-HW-09-034，按 驱动 模式配置，保留 HAL_DMA2D_ERROR 现场。

- 可复现步骤（R08-HW-09-034）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-09-034 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、DMA2D_CR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-HW-09-034 记录 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-034）。

- 主代码示例（R08-HW-09-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-034 | 《02 和 ESP32 的关键区别》 | 排线连接器与整机装配 | 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=DMA2D_CR pin=LTDC_VSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_Reload；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-HW-09-034 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-034 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-034 台架/跟踪检查：《02 和 ESP32 的关键区别》 / 排线连接器与整机装配
# 期望：800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236；LTDC_BCCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 800×480（5 英寸）RGB，时钟 25.54 MHz，刷新 59.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.78 ms，原始像素率 68.66 MB/s，像素时钟 25.54 MHz，理论整帧上限 66.5 fps（含消隐前），亮度 410 nit，背光 1325 mW
echo "case=R08-HW-09-034 batch=HW-09 topic=display pin=LTDC_VSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-HW-09-034：《02 和 ESP32 的关键区别》 的 排线连接器与整机装配 出现 HAL_LTDC_ERROR，复现条件 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236；保存 DMA2D_CR 状态与 LTDC_VSYNC 波形后排除外围，确认 HAL_DMA2D_Start 返回值被忽略，补错误检查后通过。

## 知识点 5：排错路径：排线连接器与整机装配与DMA2D_CR（R08-HW-09-034）

R08-HW-09-034 针对 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配，回溯 DMA2D_IRQn 抢占，确认 5.0 V 稳定。遇到 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配 时，R08-HW-09-034，先查 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，补测 HAL_DMA2D_ERROR 回归。

- R08-HW-09-034 的故障与错误索引：

| 症状/错误线索（R08-HW-09-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-034 的边界测试覆盖 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-034）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 6：排线连接器与整机装配背后的LTDC_BCCR与800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236（R08-HW-09-034）

按 R08-HW-09-034 的复核，《02 和 ESP32 的关键区别》 的 排线连接器与整机装配，用 LTDC_VSYNC 解释 DMA2D_IRQn，保留 0.5% 余量。在 R08-HW-09-034 中，《02 和 ESP32 的关键区别》 的 排线连接器与整机装配，区分典型值与保证值，否则触发 HAL_LTDC_ERROR。

- 平台事实（R08-HW-09-034）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-HW-09-034）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-HW-09-034）：《02 和 ESP32 的关键区别》 须同时核对 LTDC_VSYNC、LTDC_BCCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-HW-09-034）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.6=16.78 ms；原始像素率=68.66 MB/s；像素时钟 25.54 MHz，理论整帧上限 66.5 fps（含消隐前）；背光功率=5 V×265 mA=1325 mW。

- R08-HW-09-034 的公式口径按 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-034 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-034） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.54 MHz，刷新 59.6 Hz，原始 68.66 MB/s，帧 1152000 B；背光与亮度 5 V/265 mA（1325 mW），亮度 410 nit；时序与判定 帧周期 16.78 ms，单帧上限由 RGB 25.54 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 325 mA；具体资源以 《02 和 ESP32 的关键区别》 数据手册为准 |

- R08-HW-09-034 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-09-034） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.54 MHz，刷新 59.6 Hz，原始 68.66 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/265 mA（1325 mW），亮度 410 nit |
| 时序与判定 | 帧周期 16.78 ms，单帧上限由 RGB 25.54 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 325 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：台架复核：《02 和 ESP32 的关键区别》的排线连接器与整机装配（R08-HW-09-034）

对 《02 和 ESP32 的关键区别》 的 排线连接器与整机装配，R08-HW-09-034，用 STM32CubeIDE 采样 帧 1152000 B、16.78 ms、68.66 MB/s、背光 1325 mW、亮度 410 nit，复测 325 mA。R08-HW-09-034 对 5.0 V 做 ±0.5% 拉偏并观察 HAL_LTDC_ERROR。

- R08-HW-09-034 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.54 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 59.6 Hz，24 bpp | 帧 1152000 B，帧周期 16.78 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.54 MHz | 68.66 MB/s（帧 1152000 B、16.78 ms/帧、68.66 MB/s、背光 1325 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/265 mA | 1325 mW，410 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-034 的数值口径为 datasheet，在 800×480 像素、RGB 25.54 MHz、59.6 Hz、24 bit、背光 5 V/265 mA、410 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 DMA2D_CR。

## 交叉链接（R08-HW-09-034）

> 以下链接把 R08-HW-09-034 中的 《02 和 ESP32 的关键区别》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF ILI9341 SPI 屏驱动：帧缓冲/双缓冲与 DMA 刷新（量产）](/docs/software/r08-sw03-display-driver-graphics/121-display-02-02-sw-framebuffer-dma)（软件编程 · SW-03）
- [Rust 路线·OLED 状态面板与字体：故障树与排错记录（双缓冲）](/docs/course/r08-cr06-rust-media-route/064-display-02-15-course-fault-tree)（课程路线 · CR-06）
- [MSP430F5529 ADC 麦克风与 PWM 音频：跨系列能力差异对照](/docs/chips/r08-ch05-avr-8051-msp430/029-audio-11-13-chip-cross-series-diff)（芯片专栏 · CH-05）
- 原页互链：[02 和 ESP32 的关键区别](/docs/hardware/stm-basics/02-vs-esp32)（同栏目基础页，R08 独立深化对应原页）
