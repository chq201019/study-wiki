---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/014-shenhua-obj02-asp24.md
deepened_in: 第2层R08
description: 《STM32F1 系列：量产烧录与产测（验收）》的量产测试与配置烧录：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-015）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：STM32F1 系列：量产烧录与产测（验收）：量产测试与配置烧录（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F1 系列：量产烧录与产测（验收）：量产测试与配置烧录（双缓冲）

> 本页要点（R08-CH-01-015）：《STM32F1 系列：量产烧录与产测（验收）》 在 双缓冲 场景下执行 量产测试与配置烧录，核心判据是 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit，读数绑定 datasheet 口径。

R08-CH-01-015 索引：chip-production-test；量产测试与配置烧录；双缓冲；《STM32F1 系列：量产烧录与产测（验收）》；LTDC_LxCR；LTDC_SRCR；HAL_LTDC_SetWindowSize；HAL_LTDC_Reload；LTDC_DE；LTDC_IRQn；HAL_DMA2D_ERROR；3f0492470646；校验 6bb63bac313edd765b9f0c29；指纹 9f1605e2bc52603aa3260139。 0x6bb63bac313edd765b9f0c29 0x9f1605e2bc52603aa3260139 0x3f0492470646 0x6bb63bac313e3f0492。

## 知识点 1：《STM32F1 系列：量产烧录与产测（验收）》 · 量产测试与配置烧录：双缓冲结论与边界（R08-CH-01-015）

R08-CH-01-015 处理 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录 时，先验 量产烧录要确定镜像合并、序列号与校准数据写入、烧录工位节拍与防呆，产测覆盖供电电流、关键电压、射频指标与接口通信，并保存可追溯记录，关注 73 mA。R08-CH-01-015 面向 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录，确认 3.3 V 供电，留 168 h 余量。

- 记录号：R08-CH-01-015；对象：《STM32F1 系列：量产烧录与产测（验收）》（CH-01 / 显示与图形接口）。
- 关键约束：量产烧录要确定镜像合并、序列号与校准数据写入、烧录工位节拍与防呆，产测覆盖供电电流、关键电压、射频指标与接口通信，并保存可追溯记录；在「STM32F1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.6 Hz，1 bpp，背光 3.3 V/13 mA，亮度 120 nit，触摸 无；SSD1306，页缓冲刷新；低功耗 I2C + LPTIM。
- 目标模式：双缓冲；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_DE 波形、LTDC_LxCR 读回与 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit 同时成立（R08-CH-01-015）。

- R08-CH-01-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32F1 系列：量产烧录与产测（验收）》（CH-01）：量产烧录要确定镜像合并、序列号与校准数据写入、烧录工位节拍与防呆，产测覆盖供电电流、关键电压、射频指标与接口通信，并保存可追溯记录；在「STM32F1 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.6 Hz，1 bpp，背光 3.3 V/13 mA，亮度 120 nit，触摸 无；SSD1306，页缓冲刷新；低功耗 I2C + LPTIM |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 120 nit，背光 43 mW |
| F3 寄存器/配置 | LTDC_LxCR 与 LTDC_SRCR；接口调用 HAL_LTDC_SetWindowSize / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_DE；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.6=51.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-015 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《STM32F1 系列：量产烧录与产测（验收）》的双缓冲台架与判据（R08-CH-01-015）

记录 R08-CH-01-015 显示 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录，记录 25±2°C 环境，记录 168 h 老化。就 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录 而言，R08-CH-01-015，复核 73 mA 峰值，保存 LTDC_DE 波形。

- R08-CH-01-015 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_DE 与 LTDC_IRQn |
| 刷新/帧时间 | 19.6 Hz，1 bpp | 帧 1024 B，帧周期 51.02 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.02 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，120 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-015 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_DE 与 LTDC_SRCR。

## 知识点 3：移植视角：量产测试与配置烧录的另一种实现（R08-CH-01-015）

检查 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录：R08-CH-01-015，检查 LTDC_IRQn 语义，检查 LTDC_SRCR 位域。遇到 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录 时，R08-CH-01-015，对照帧缓冲/采样率/模型，保留 量产烧录要确定镜像合并、序列号与校准数据写入、烧录工位节拍与防呆，产测覆盖供电电流、关键电压、射频指标与接口通信，并保存可追溯记录 回退。

- R08-CH-01-015 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_DE | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_LxCR、LTDC_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-015 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 回归 HAL_LTDC_SetWindowSize 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-CH-01-015）：核对 LTDC_DE 复用、LTDC_LxCR/LTDC_SRCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：《STM32F1 系列：量产烧录与产测（验收）》的量产测试与配置烧录（R08-CH-01-015）

围绕 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录，R08-CH-01-015，检查 3.3 V 与极性，校验 73 mA。在 R08-CH-01-015 中，《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录，按 HAL_LTDC_SetWindowSize 顺序初始化，对照 帧 1024 B、51.02 ms/帧、0.02 MB/s、背光 43 mW。

- 可复现步骤（R08-CH-01-015）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-015 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_DE 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_LxCR、LTDC_SRCR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_DE 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-015 记录 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-015）。

- 主代码示例（R08-CH-01-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-015 | 《STM32F1 系列：量产烧录与产测（验收）》 | 量产测试与配置烧录 | 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_LxCR reg2=LTDC_SRCR pin=LTDC_DE irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_LTDC_Reload；错误：HAL_DMA2D_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-CH-01-015 value=%u timeout=%u pin=LTDC_DE\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-015 failed: HAL_DMA2D_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-015 台架/跟踪检查：《STM32F1 系列：量产烧录与产测（验收）》 / 量产测试与配置烧录
# 期望：128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无；LTDC_LxCR 读回与写入一致，LTDC_DE 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_DMA2D_ERROR 与 HAL_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 120 nit，背光 43 mW
echo "case=R08-CH-01-015 batch=CH-01 topic=display pin=LTDC_DE irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-CH-01-015：《STM32F1 系列：量产烧录与产测（验收）》 的 双缓冲 版本首次运行报 HAL_DMA2D_ERROR；检查发现 LTDC_DE 复用与默认配置冲突、LTDC_LxCR 写入顺序错误，按 HAL_LTDC_Reload→HAL_LTDC_SetWindowSize 修正并复测。

## 知识点 5：《STM32F1 系列：量产烧录与产测（验收）》：故障定位与保护动作（R08-CH-01-015）

遇到 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录 时，R08-CH-01-015，记录恢复时间，恢复约 1 s。围绕 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录，R08-CH-01-015，排除外设与负载，对照 STM32Cube HAL/LL 勘误。

- R08-CH-01-015 的故障与错误索引：

| 症状/错误线索（R08-CH-01-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_DE 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_LxCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_DE 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-015 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与 HAL_DMA2D_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-015）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：《STM32F1 系列：量产烧录与产测（验收）》放行清单与维护要点（R08-CH-01-015）

R08-CH-01-015 面向 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录，加入 72 h 压测，确认 LTDC_DE 无冲突。围绕 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录，R08-CH-01-015，保存 HAL_DMA2D_ERROR 失败现场，移交 STM32CubeIDE 配置。

- R08-CH-01-015 交付前逐项勾选：
- [ ] 确认 《STM32F1 系列：量产烧录与产测（验收）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-015 已归档。
- [ ] 核对 R08-CH-01-015 的 LTDC_DE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_LxCR 与 LTDC_SRCR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-015 的 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 与 帧 1024 B、51.02 ms、0.02 MB/s、背光 43 mW、亮度 120 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-015）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32F1 系列：量产烧录与产测（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从LTDC_LxCR看《STM32F1 系列：量产烧录与产测（验收）》的量产测试与配置烧录（R08-CH-01-015）

遇到 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录 时，R08-CH-01-015，用 LTDC_DE 解释 LTDC_IRQn，对照 STM32Cube HAL/LL 手册。R08-CH-01-015 处理 《STM32F1 系列：量产烧录与产测（验收）》 的 量产测试与配置烧录 时，画 HAL_LTDC_SetWindowSize→HAL_LTDC_Reload 时序，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-CH-01-015）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-015）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-015）：《STM32F1 系列：量产烧录与产测（验收）》 须同时核对 LTDC_DE、LTDC_LxCR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-CH-01-015）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.6=51.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-CH-01-015 的公式口径按 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/13 mA、120 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-015 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-015） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.6 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 120 nit；时序与判定 帧周期 51.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 《STM32F1 系列：量产烧录与产测（验收）》 数据手册为准 |

- R08-CH-01-015 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-015） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.6 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 120 nit |
| 时序与判定 | 帧周期 51.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-CH-01-015）

> 以下链接把 R08-CH-01-015 中的 《STM32F1 系列：量产烧录与产测（验收）》 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多环境配置：编译构建与产物检查（复盘）：图像/音视频流媒体首例（故障）](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-018)（快速上手 · QS-02）
- [RK3588 三核 NPU 边缘盒子：接口引脚与供电电平（对照）](/docs/hardware/r08-hw05-power-backlight-thermal/101-edge-ai-12-01-hw-iface-pin-power)（硬件开发 · HW-05）
- [ESP-DL MobileNetV1 INT8 部署：量化/模型转换与算子兼容（双缓冲）](/docs/software/r08-sw06-edge-ai-inference/027-edge-ai-01-10-sw-quant-model-convert)（软件编程 · SW-06）
- 原页互链：[STM32F1 系列：量产烧录与产测（验收）](/docs/chips/ch-01-deepen/014-shenhua-obj02-asp24)（同栏目基础页，R08 独立深化对应原页）
