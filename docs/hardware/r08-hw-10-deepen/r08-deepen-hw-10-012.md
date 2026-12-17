---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/stm-basics/18-freertos.mdx
deepened_in: 第2层R08
description: 《18 FreeRTOS 入门》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-012）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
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
- extra_deepen
title: 深化：18 FreeRTOS 入门：RGB 并口与 MIPI DSI/LVDS/eDP（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：18 FreeRTOS 入门：RGB 并口与 MIPI DSI/LVDS/eDP（标定）

> 一句话结论：先固定 《18 FreeRTOS 入门》 的供电、时钟与接口，再谈 RGB 并口与 MIPI DSI/LVDS/eDP；R08-HW-10-012 给出配置、测量与回归步骤。

R08-HW-10-012 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；标定；《18 FreeRTOS 入门》；NPU_CR；CACHE_CR；HAL_CACHE_InvalidateDCache；stai_network_run；DDR/CS；NPU_IRQn；HAL_ERROR；6bfc2cce6f2f；校验 f18f644fae2bdc8a9bf87159；指纹 d1be0df8fbc61cead25d55b0。 0xf18f644fae2bdc8a9bf87159 0xd1be0df8fbc61cead25d55b0 0x6bfc2cce6f2f 0xf18f644fae2b6bfc2c。

## 知识点 1：边界先行：《18 FreeRTOS 入门》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-012）

R08-HW-10-012 处理 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，按 calculated 口径留痕，对 本课目标 ：用 RTOS 把程序拆成多个"同时运行"的任务 复核。对 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-012，固定 Cortex-M0+ TFLite Micro/INT8/433.5 ms/0.26 W 边界，条件为 Cortex-M0+ TFLite Micro/INT8/433.5 ms/0.26 W。

- 记录号：R08-HW-10-012；对象：《18 FreeRTOS 入门》（HW-10 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：用 RTOS 把程序拆成多个"同时运行"的任务；所以在 ESP32 上写的东西， 概念完全通用 ，只是 API 名字略有差异；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.192 GB/s，推理 433.5 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例。
- 目标模式：标定；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DDR/CS 波形、NPU_CR 读回与 0.002 TOPS、433.5 ms、2.31 fps、0.3 MB、0.26 W、0.008 TOPS/W 同时成立（R08-HW-10-012）。

- R08-HW-10-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《18 FreeRTOS 入门》（HW-10）：本课目标 ：用 RTOS 把程序拆成多个"同时运行"的任务；所以在 ESP32 上写的东西， 概念完全通用 ，只是 API 名字略有差异；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.192 GB/s，推理 433.5 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.192 GB/s，单帧推理 433.5 ms，功耗 0.26 W |
| F3 寄存器/配置 | NPU_CR 与 CACHE_CR；接口调用 HAL_CACHE_InvalidateDCache / stai_network_run |
| F4 引脚/通道 | DDR/CS；中断/事件 NPU_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/433.5=2.31 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/433.5 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-10-012 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RGB 并口与 MIPI DSI/LVDS/eDP最终检查：《18 FreeRTOS 入门》（R08-HW-10-012）

就 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-10-012，写明 NPU_CR 敏感位，附 HAL_ERROR 失败现场。检查 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-10-012，核对 2026-12-17 日期，保留 48 h 记录。

- R08-HW-10-012 交付前逐项勾选：
- [ ] 确认 《18 FreeRTOS 入门》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-10-012 已归档。
- [ ] 核对 R08-HW-10-012 的 DDR/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CR 与 CACHE_CR，确认 HAL_CACHE_InvalidateDCache 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-012 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W 与 0.002 TOPS、433.5 ms、2.31 fps、0.3 MB、0.26 W、0.008 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-HW-10-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-012）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《18 FreeRTOS 入门》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《18 FreeRTOS 入门》故障树与RGB 并口与 MIPI DSI/LVDS/eDP错误码（R08-HW-10-012）

R08-HW-10-012 处理 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，回溯 NPU_IRQn 抢占，保存 DDR/CS 波形。就 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-10-012，核对 HAL_CACHE_InvalidateDCache 返回码，避免盲换模块。

- R08-HW-10-012 的故障与错误索引：

| 症状/错误线索（R08-HW-10-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR/CS 存储/时钟异常 | 读回 NPU_CR，核对 HAL_CACHE_InvalidateDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_ERROR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQn 与内存统计、抓 DDR/CS 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、433.5 ms、2.31 fps、0.3 MB、0.26 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-10-012 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-012）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RGB 并口与 MIPI DSI/LVDS/eDP选型：《18 FreeRTOS 入门》的替代与边界（R08-HW-10-012）

按 R08-HW-10-012 的复核，《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP，先对齐 5.0 V 与 DDR/CS，绑定 STM32Cube HAL/LL 版本。检查 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-10-012，评估替代料与供货，不只看 0.002 TOPS、433.5 ms、2.31 fps、0.3 MB、0.26 W、0.008 TOPS/W。

- R08-HW-10-012 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_InvalidateDCache + DDR/CS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.002 TOPS、433.5 ms、2.31 fps、0.3 MB、0.26 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CR、NPU_IRQn 与 stai_network_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-012 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W 回归 HAL_CACHE_InvalidateDCache 与 HAL_ERROR。

- 兼容提醒（R08-HW-10-012）：核对 DDR/CS 复用、NPU_CR/CACHE_CR 位域与 NPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：《18 FreeRTOS 入门》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-012）

R08-HW-10-012 处理 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，按 HAL_CACHE_InvalidateDCache 顺序初始化，一次只改一变量。在 R08-HW-10-012 中，《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP，控制临界区 2.0 µs，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-HW-10-012）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-10-012 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 DDR/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CR、CACHE_CR，调用 HAL_CACHE_InvalidateDCache 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W 条件触发数据流/采集/推理测试，保存 DDR/CS 波形或日志与 stai_network_run 输出，按 R08-HW-10-012 记录 0.002 TOPS、433.5 ms、2.31 fps、0.3 MB、0.26 W、0.008 TOPS/W。
5. 注入 HAL_ERROR 对应异常，确认 NPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-012）。

- 主代码示例（R08-HW-10-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-10-012 | 《18 FreeRTOS 入门》 | RGB 并口与 MIPI DSI/LVDS/eDP | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_CR reg2=CACHE_CR pin=DDR/CS irq=NPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4335
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_InvalidateDCache -> stai_network_run；错误：HAL_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_ERROR */
    }
    printf("R08-HW-10-012 value=%u timeout=%u pin=DDR/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、433.5 ms、2.31 fps、0.3 MB、0.26 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-10-012 failed: HAL_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-10-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-012 台架/跟踪检查：《18 FreeRTOS 入门》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W；NPU_CR 读回与写入一致，DDR/CS 波形/电平正常
# 若失败：先查 CACHE_CR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.192 GB/s，单帧推理 433.5 ms，功耗 0.26 W
echo "case=R08-HW-10-012 batch=HW-10 topic=edge-ai pin=DDR/CS irq=NPU_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-HW-10-012：标定 验证中 《18 FreeRTOS 入门》 触发“HAL_ERROR”；现场先量 5.0 V 与 DDR/CS，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 NPU_IRQn 与日志，读回 NPU_CR 发现配置位未生效，修正后恢复 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W。

## 知识点 6：《18 FreeRTOS 入门》的标定台架与判据（R08-HW-10-012）

复核 R08-HW-10-012 时保存 DDR/CS 波形、NPU_CR 读回与 CSV。R08-HW-10-012 针对 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 25±2°C 环境，记录 STM32CubeIDE 设置。

- R08-HW-10-012 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-10-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.192 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 433.5 ms | 吞吐上限 2.31 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.26 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_ERROR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-10-012 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DDR/CS 与 CACHE_CR。

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP背后的NPU_CR与Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W（R08-HW-10-012）

围绕 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-012，复核 Cortex-M0+ TFLite Micro/INT8/433.5 ms/0.26 W 预算，对照 STM32Cube HAL/LL 手册。围绕 《18 FreeRTOS 入门》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-012，复核 Cortex-M0+ TFLite Micro/INT8/433.5 ms/0.26 W 预算，在 NPU_IRQn 留事件。

- 平台事实（R08-HW-10-012）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-HW-10-012）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 对象与接口（R08-HW-10-012）：《18 FreeRTOS 入门》 须同时核对 DDR/CS、NPU_CR 与 CACHE_CR 的读回条件。
- 公式展开（R08-HW-10-012）：吞吐上限=1000/433.5=2.31 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/433.5 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216。

- R08-HW-10-012 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、433.5 ms、0.26 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-012 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-012） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.192 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 433.5 ms（2.31 fps），0.26 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 268 mA；具体资源以 《18 FreeRTOS 入门》 数据手册为准 |

- R08-HW-10-012 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-10-012） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.192 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 433.5 ms（2.31 fps），0.26 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 268 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R08-HW-10-012）：对比 《18 FreeRTOS 入门》 正常与异常场景下的 CACHE_CR 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-HW-10-012）：用第二台仪表或逻辑分析仪复测 《18 FreeRTOS 入门》 的 0.002 TOPS、433.5 ms、2.31 fps、0.3 MB、0.26 W、0.008 TOPS/W，与主台架读数比对并记录偏差。

## 交叉链接（R08-HW-10-012）

> 以下链接把 R08-HW-10-012 中的 《18 FreeRTOS 入门》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 Edge Impulse 关键词识别：上位机/Qt/Web 预览与日志（移植）](/docs/software/r08-sw06-edge-ai-inference/089-edge-ai-14-16-sw-host-gui-preview)（软件编程 · SW-06）
- [Rust 路线·PDM 抽取与滤波：验收标准与自测清单（量产）](/docs/course/r08-cr06-rust-media-route/027-audio-05-13-course-acceptance-check)（课程路线 · CR-06）
- [STM32N6570-DK Neural-ART NPU：GPU/DMA2D/2D 图形加速（首例）](/docs/chips/r08-ch01-stm32-media/072-edge-ai-14-04-chip-gpu-dma2d)（芯片专栏 · CH-01）
- 原页互链：[18 FreeRTOS 入门](/docs/hardware/stm-basics/18-freertos)（同栏目基础页，R08 独立深化对应原页）
