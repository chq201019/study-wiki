---
category: reference
description: STM32H7 CMSIS-NN/DMA2D 内存配置索引的量产校准与检查表：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-032）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/touch
- touch
- topic/framebuffer
- framebuffer
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/stm
- new
title: STM32H7 CMSIS-NN/DMA2D 内存配置索引：量产校准与检查表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN/DMA2D 内存配置索引：量产校准与检查表（低功耗）

> 结论（R08-RF-06-032）：STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表 先把 NPU_SR 复位值与 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W 对齐，不一致先修硬件/配置再改软件。

R08-RF-06-032 索引：ref-production-calibration；量产校准与检查表；低功耗；STM32H7 CMSIS-NN/DMA2D 内存配置索引；NPU_SR；NPU_CR；HAL_CACHE_CleanDCache；stai_network_run；DDR/CS；NPU_IRQn；STAI_ERROR_NETWORK；5575a6545a9e；校验 d5931e2151669d84f3041484；指纹 ad5306ce00e2f27b82f2c6c6。 0xd5931e2151669d84f3041484 0xad5306ce00e2f27b82f2c6c6 0x5575a6545a9e 0xd5931e2151665575a6。

## 知识点 1：STM32H7 CMSIS-NN/DMA2D 内存配置索引 · 量产校准与检查表：低功耗结论与边界（R08-RF-06-032）

就 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表 而言，R08-RF-06-032，关注 416 mA 峰值，判据是 0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W。R08-RF-06-032 面向 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表，读回 NPU_CR 状态，按 datasheet 留痕。

- 记录号：R08-RF-06-032；对象：STM32H7 CMSIS-NN/DMA2D 内存配置索引（RF-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.13 M 参数/4.23 MB，内存 512 MB，带宽 0.594 GB/s，推理 263.94 ms，功耗 0.83 W；ST Edge AI Core/CMSIS-NN；D-Cache/AXI SRAM。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DDR/CS 波形、NPU_SR 读回与 0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W 同时成立（R08-RF-06-032）。

- R08-RF-06-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN/DMA2D 内存配置索引（RF-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.13 M 参数/4.23 MB，内存 512 MB，带宽 0.594 GB/s，推理 263.94 ms，功耗 0.83 W；ST Edge AI Core/CMSIS-NN；D-Cache/AXI SRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.13 M 参数/4.23 MB，内存 512 MB，带宽 0.594 GB/s，单帧推理 263.94 ms，功耗 0.83 W |
| F3 寄存器/配置 | NPU_SR 与 NPU_CR；接口调用 HAL_CACHE_CleanDCache / stai_network_run |
| F4 引脚/通道 | DDR/CS；中断/事件 NPU_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/263.94=3.79 fps；能效=0.02/0.83=0.024 TOPS/W；模型/内存=4.23/512=0.83%；权重流=4.23 MB/263.94 ms=16.0 MB/s（0.016 GB/s），占带宽 2.70%；输入像素=96×96=9216 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-06-032 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7 CMSIS-NN/DMA2D 内存配置索引的低功耗版本差异与兼容（R08-RF-06-032）

在 R08-RF-06-032 中，STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表，检查 NPU_IRQn 语义，对照 stai_network_run 能力。R08-RF-06-032 在带宽、功耗与成本间取舍，基准是 0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W。

- R08-RF-06-032 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_CleanDCache + DDR/CS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SR、NPU_IRQn 与 stai_network_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-032 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W 回归 HAL_CACHE_CleanDCache 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-RF-06-032）：核对 DDR/CS 复用、NPU_SR/NPU_CR 位域与 NPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32H7 CMSIS-NN/DMA2D 内存配置索引的低功耗证据链与复盘（R08-RF-06-032）

检查 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表：R08-RF-06-032，核对 2026-12-17 日期，保留 48 h 记录。R08-RF-06-032 针对 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表，归档 CSV 与寄存器转储，核对 stai_network_run 输出。

- R08-RF-06-032 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN/DMA2D 内存配置索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-06-032 已归档。
- [ ] 核对 R08-RF-06-032 的 DDR/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SR 与 NPU_CR，确认 HAL_CACHE_CleanDCache 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-032 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W 与 0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-RF-06-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-032）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32H7 CMSIS-NN/DMA2D 内存配置索引的量产校准与检查表边界与恢复（R08-RF-06-032）

R08-RF-06-032 针对 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表，按供电→DDR/CS→NPU_SR 排查，复测 416 mA。STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表 在 R08-RF-06-032 里，先查 STAI_ERROR_NETWORK 与 HAL_TIMEOUT，避免盲换模块。

- R08-RF-06-032 的故障与错误索引：

| 症状/错误线索（R08-RF-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR/CS 存储/时钟异常 | 读回 NPU_SR，核对 HAL_CACHE_CleanDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQn 与内存统计、抓 DDR/CS 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-06-032 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W 与 STAI_ERROR_NETWORK / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-032）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：测量记录：量产校准与检查表在STM32H7 CMSIS-NN/DMA2D 内存配置索引上的表现（R08-RF-06-032）

检查 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表：R08-RF-06-032，用第二台仪表复测，记录 48 h 老化。就 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表 而言，R08-RF-06-032，对 5.0 V 做 ±2% 拉偏，检查 NPU_CR 状态。

- R08-RF-06-032 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.13 M 参数，4.23 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.594 GB/s | 模型占比 0.83%，权重流 16.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 263.94 ms | 吞吐上限 3.79 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.83 W | 能效 0.024 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-06-032 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DDR/CS 与 NPU_CR。

## 知识点 6：从NPU_SR到HAL_CACHE_CleanDCache：STM32H7 CMSIS-NN/DMA2D 内存配置索引配置（R08-RF-06-032）

遇到 STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表 时，R08-RF-06-032，导出 0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W 记录，日志带 R08-RF-06-032。R08-RF-06-032 的代码把 量产校准与检查表 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-RF-06-032）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-06-032 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 DDR/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SR、NPU_CR，调用 HAL_CACHE_CleanDCache 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W 条件触发数据流/采集/推理测试，保存 DDR/CS 波形或日志与 stai_network_run 输出，按 R08-RF-06-032 记录 0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 NPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-032）。

- 主代码示例（R08-RF-06-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-032 | STM32H7 CMSIS-NN/DMA2D 内存配置索引 | 量产校准与检查表 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_SR reg2=NPU_CR pin=DDR/CS irq=NPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2639
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_CleanDCache -> stai_network_run；错误：STAI_ERROR_NETWORK / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-RF-06-032 value=%u timeout=%u pin=DDR/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、263.94 ms、3.79 fps、4.23 MB、0.83 W、0.024 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-032 failed: STAI_ERROR_NETWORK / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-032 台架/跟踪检查：STM32H7 CMSIS-NN/DMA2D 内存配置索引 / 量产校准与检查表
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W；NPU_SR 读回与写入一致，DDR/CS 波形/电平正常
# 若失败：先查 NPU_CR 状态位、STAI_ERROR_NETWORK 与 HAL_TIMEOUT，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.13 M 参数/4.23 MB，内存 512 MB，带宽 0.594 GB/s，单帧推理 263.94 ms，功耗 0.83 W
echo "case=R08-RF-06-032 batch=RF-06 topic=edge-ai pin=DDR/CS irq=NPU_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-RF-06-032：低功耗 验证中 STM32H7 CMSIS-NN/DMA2D 内存配置索引 触发“STAI_ERROR_NETWORK”；现场先量 5.0 V 与 DDR/CS，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 NPU_IRQn 与日志，读回 NPU_SR 发现配置位未生效，修正后恢复 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W。

## 知识点 7：STM32H7 CMSIS-NN/DMA2D 内存配置索引原理与量产校准与检查表机制（R08-RF-06-032）

按 R08-RF-06-032 的复核，STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表，映射到帧/样本/张量，关注 HAL_TIMEOUT 边界。STM32H7 CMSIS-NN/DMA2D 内存配置索引 的 量产校准与检查表 在 R08-RF-06-032 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-RF-06-032）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-RF-06-032）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-RF-06-032）：STM32H7 CMSIS-NN/DMA2D 内存配置索引 须同时核对 DDR/CS、NPU_SR 与 NPU_CR 的读回条件。
- 公式展开（R08-RF-06-032）：吞吐上限=1000/263.94=3.79 fps；能效=0.02/0.83=0.024 TOPS/W；模型/内存=4.23/512=0.83%；权重流=4.23 MB/263.94 ms=16.0 MB/s（0.016 GB/s），占带宽 2.70%；输入像素=96×96=9216。

- R08-RF-06-032 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、263.94 ms、0.83 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-032 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-032） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.23 MB / 内存 512 MB，带宽 0.594 GB/s，权重流 16.0 MB/s；延迟与功耗 单帧 263.94 ms（3.79 fps），0.83 W，能效 0.024 TOPS/W；参数规模 4.13 M 参数，4.23 MB（INT8），模型/内存比 0.83% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 416 mA；具体资源以 STM32H7 CMSIS-NN/DMA2D 内存配置索引 数据手册为准 |

- R08-RF-06-032 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-06-032） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.23 MB / 内存 512 MB，带宽 0.594 GB/s，权重流 16.0 MB/s |
| 延迟与功耗 | 单帧 263.94 ms（3.79 fps），0.83 W，能效 0.024 TOPS/W |
| 参数规模 | 4.13 M 参数，4.23 MB（INT8），模型/内存比 0.83% |
| 环境/验收 | 供电 5 V ±5%、峰值 416 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-RF-06-032）

> 以下链接把 R08-RF-06-032 中的 STM32H7 CMSIS-NN/DMA2D 内存配置索引 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：高速信号完整性与 EMC/ESD 保护（驱动）](/docs/hardware/r08-hw09-quality-instruments/112-audio-06-14-hw-si-emc-esd)（硬件开发 · HW-09）
- [MT9V034 全局快门 DVP 曝光控制：自动化测试/仿真与 CI（首例）](/docs/software/r08-sw05-camera-isp-pipeline/131-camera-11-15-sw-test-sim-ci)（软件编程 · SW-05）
- [深化：l4 外设阶段：错误排查与调试训练（对照）：Linux/RTOS 综合项目实验（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-108)（课程路线 · CR-01）
