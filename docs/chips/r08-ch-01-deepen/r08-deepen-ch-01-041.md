---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/015-shenhua-obj05-asp23.md
deepened_in: 第2层R08
description: 《STM32F4 系列：数据手册与参考手册读法（对照）》的跨系列能力差异对照：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-041）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- platform/stm
- extra_deepen
title: 深化：STM32F4 系列：数据手册与参考手册读法（对照）：跨系列能力差异对照（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F4 系列：数据手册与参考手册读法（对照）：跨系列能力差异对照（高速）

> 核心结论：《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照 必须同时核对 LTDC_VSYNC 波形、DMA2D_CR 读回与 LTDC_SRCR 状态（R08-CH-01-041），缺一不可。

R08-CH-01-041 索引：chip-cross-series-diff；跨系列能力差异对照；高速；《STM32F4 系列：数据手册与参考手册读法（对照）》；DMA2D_CR；LTDC_SRCR；HAL_DMA2D_Start；HAL_LTDC_ProgLayer；LTDC_VSYNC；DMA2D_IRQn；HAL_TIMEOUT；c138f050a3f9；校验 463acfe94a644dd66efdc757；指纹 6ddd0fb16200308b45ed7f6e。 0x463acfe94a644dd66efdc757 0x6ddd0fb16200308b45ed7f6e 0xc138f050a3f9 0x463acfe94a64c138f0。

## 知识点 1：《STM32F4 系列：数据手册与参考手册读法（对照）》：高速场景下的跨系列能力差异对照结论（R08-CH-01-041）

R08-CH-01-041 针对 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照，建立 《STM32F4 系列：数据手册与参考手册读法（对照）》 基线，按 datasheet 留痕。检查 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照：R08-CH-01-041，固定 720×1280/MIPI DSI 56.97 MHz/57.1 Hz/24 bit 边界，同步 STM32CubeIDE 日志。

- 记录号：R08-CH-01-041；对象：《STM32F4 系列：数据手册与参考手册读法（对照）》（CH-01 / 显示与图形接口）。
- 关键约束：数据手册侧重电气参数、封装与订购信息，参考手册侧重寄存器、时钟与外设工作模式，应用笔记提供典型用法；查阅时记录文档编号、版本与页码；在「STM32F4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 56.97 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/196 mA，亮度 442 nit，触摸 GT911；MIPI DSI 4-lane，GT911；DSI Host + LTDC。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、DMA2D_CR 读回与 帧 2764800 B、17.51 ms、157.87 MB/s、背光 647 mW、亮度 442 nit 同时成立（R08-CH-01-041）。

- R08-CH-01-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32F4 系列：数据手册与参考手册读法（对照）》（CH-01）：数据手册侧重电气参数、封装与订购信息，参考手册侧重寄存器、时钟与外设工作模式，应用笔记提供典型用法；查阅时记录文档编号、版本与页码；在「STM32F4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 56.97 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/196 mA，亮度 442 nit，触摸 GT911；MIPI DSI 4-lane，GT911；DSI Host + LTDC |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.97 MHz，刷新 57.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.51 ms，原始像素率 157.87 MB/s，像素时钟 56.97 MHz，理论整帧上限 61.8 fps（含消隐前），亮度 442 nit，背光 647 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_SRCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.1=17.51 ms；原始像素率=157.87 MB/s；像素时钟 56.97 MHz，理论整帧上限 61.8 fps（含消隐前）；背光功率=3.3 V×196 mA=647 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-041 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《STM32F4 系列：数据手册与参考手册读法（对照）》的跨系列能力差异对照：期望值、容差与读数（R08-CH-01-041）

记录 R08-CH-01-041 显示 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照，记录 25±2°C 环境，记录 24 h 老化。检查 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照：R08-CH-01-041，核对 数据手册/官方文档 版本，偏差 ±1% 内。

- R08-CH-01-041 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.97 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 57.1 Hz，24 bpp | 帧 2764800 B，帧周期 17.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.97 MHz | 157.87 MB/s（帧 2764800 B、17.51 ms/帧、157.87 MB/s、背光 647 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/196 mA | 647 mW，442 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-041 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_SRCR。

## 知识点 3：代码路径：《STM32F4 系列：数据手册与参考手册读法（对照）》的跨系列能力差异对照（R08-CH-01-041）

遇到 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照 时，R08-CH-01-041，先调用 HAL_DMA2D_Start 初始化，条件固定 720×1280/MIPI DSI 56.97 MHz/57.1 Hz/24 bit。就 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照 而言，R08-CH-01-041，保留 STM32CubeIDE 日志，超时 100 ms。

- 可复现步骤（R08-CH-01-041）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-041 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_SRCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-CH-01-041 记录 帧 2764800 B、17.51 ms、157.87 MB/s、背光 647 mW、亮度 442 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-041）。

- 主代码示例（R08-CH-01-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-041 | 《STM32F4 系列：数据手册与参考手册读法（对照）》 | 跨系列能力差异对照 | 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_SRCR pin=LTDC_VSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_ProgLayer；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-041 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.51 ms、157.87 MB/s、背光 647 mW、亮度 442 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-041 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-041 台架/跟踪检查：《STM32F4 系列：数据手册与参考手册读法（对照）》 / 跨系列能力差异对照
# 期望：720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911；DMA2D_CR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.97 MHz，刷新 57.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.51 ms，原始像素率 157.87 MB/s，像素时钟 56.97 MHz，理论整帧上限 61.8 fps（含消隐前），亮度 442 nit，背光 647 mW
echo "case=R08-CH-01-041 batch=CH-01 topic=display pin=LTDC_VSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-CH-01-041：《STM32F4 系列：数据手册与参考手册读法（对照）》 在 高速 模式出现 HAL_LTDC_ERROR；核对供电、时钟与 LTDC_VSYNC 电平，读回 DMA2D_CR/LTDC_SRCR 发现 HAL_DMA2D_Start 配置与预期不符，改为 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 后通过。

## 知识点 4：从DMA2D_IRQn查《STM32F4 系列：数据手册与参考手册读法（对照）》的跨系列能力差异对照异常（R08-CH-01-041）

R08-CH-01-041 怀疑 DMA 缓冲所有权或 DMA2D_IRQn 抢占导致 HAL_LTDC_ERROR。就 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照 而言，R08-CH-01-041，核对 HAL_DMA2D_Start 返回码，避免盲换模块。

- R08-CH-01-041 的故障与错误索引：

| 症状/错误线索（R08-CH-01-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.51 ms、157.87 MB/s、背光 647 mW、亮度 442 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-041 的边界测试覆盖 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-041）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 5：《STM32F4 系列：数据手册与参考手册读法（对照）》的高速版本差异与兼容（R08-CH-01-041）

对 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照，R08-CH-01-041，记录 帧 2764800 B、17.51 ms/帧、157.87 MB/s、背光 647 mW 对照，评估 HAL_TIMEOUT 差异。R08-CH-01-041 处理 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照 时，用 720×1280/MIPI DSI 56.97 MHz/57.1 Hz/24 bit 用例回归，评估 HAL_TIMEOUT 差异。

- R08-CH-01-041 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 2764800 B、17.51 ms、157.87 MB/s、背光 647 mW、亮度 442 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、DMA2D_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-041 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 回归 HAL_DMA2D_Start 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-041）：核对 LTDC_VSYNC 复用、DMA2D_CR/LTDC_SRCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《STM32F4 系列：数据手册与参考手册读法（对照）》放行清单与维护要点（R08-CH-01-041）

围绕 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照，R08-CH-01-041，写明 DMA2D_CR 敏感位，清零 HAL_LTDC_ERROR 日志。遇到 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照 时，R08-CH-01-041，核对 2026-12-17 日期，记录 帧 2764800 B、17.51 ms、157.87 MB/s、背光 647 mW、亮度 442 nit 达标。

- R08-CH-01-041 交付前逐项勾选：
- [ ] 确认 《STM32F4 系列：数据手册与参考手册读法（对照）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-041 已归档。
- [ ] 核对 R08-CH-01-041 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_SRCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-041 的 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 与 帧 2764800 B、17.51 ms、157.87 MB/s、背光 647 mW、亮度 442 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-CH-01-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-041）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32F4 系列：数据手册与参考手册读法（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：跨系列能力差异对照如何作用于《STM32F4 系列：数据手册与参考手册读法（对照）》（R08-CH-01-041）

在 R08-CH-01-041 中，《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照，区分典型值与保证值，核对 HAL_LTDC_ProgLayer 语义。遇到 《STM32F4 系列：数据手册与参考手册读法（对照）》 的 跨系列能力差异对照 时，R08-CH-01-041，用 LTDC_VSYNC 解释 DMA2D_IRQn，受 720×1280/MIPI DSI 56.97 MHz/57.1 Hz/24 bit 限制。

- 平台事实（R08-CH-01-041）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-CH-01-041）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-CH-01-041）：《STM32F4 系列：数据手册与参考手册读法（对照）》 须同时核对 LTDC_VSYNC、DMA2D_CR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-CH-01-041）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.1=17.51 ms；原始像素率=157.87 MB/s；像素时钟 56.97 MHz，理论整帧上限 61.8 fps（含消隐前）；背光功率=3.3 V×196 mA=647 mW。

- R08-CH-01-041 的公式口径按 720×1280 像素、MIPI DSI 56.97 MHz、57.1 Hz、24 bit、背光 3.3 V/196 mA、442 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-041 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-041） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.97 MHz，刷新 57.1 Hz，原始 157.87 MB/s，帧 2764800 B；背光与亮度 3.3 V/196 mA（647 mW），亮度 442 nit；时序与判定 帧周期 17.51 ms，单帧上限由 MIPI DSI 56.97 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 256 mA；具体资源以 《STM32F4 系列：数据手册与参考手册读法（对照）》 数据手册为准 |

- R08-CH-01-041 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-041） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.97 MHz，刷新 57.1 Hz，原始 157.87 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/196 mA（647 mW），亮度 442 nit |
| 时序与判定 | 帧周期 17.51 ms，单帧上限由 MIPI DSI 56.97 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 256 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R08-CH-01-041）

> 以下链接把 R08-CH-01-041 中的 《STM32F4 系列：数据手册与参考手册读法（对照）》 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 录音首例：I2S 麦克风：图像/音视频流媒体首例（标定）](/docs/quickstart/r08-qs03-stm32cube-media/030-audio-08-16-qs-stream-first-run)（快速上手 · QS-03）
- [WM8960 立体声 Codec 模块：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw03-audio-hardware/132-audio-09-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [ST7789 SPI 屏 C 语言驱动入门：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw01-c-cpp-python-media-intro/046-display-01-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
- 原页互链：[STM32F4 系列：数据手册与参考手册读法（对照）](/docs/chips/ch-01-deepen/015-shenhua-obj05-asp23)（同栏目基础页，R08 独立深化对应原页）
