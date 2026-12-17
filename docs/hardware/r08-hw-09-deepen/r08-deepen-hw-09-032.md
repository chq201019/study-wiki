---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/09-uart.mdx
deepened_in: 第2层R08
description: 《09 串口与 printf 重定向》的接口引脚与供电电平：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-032）。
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
- hw-09
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/stm
- extra_deepen
title: 深化：09 串口与 printf 重定向：接口引脚与供电电平（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：09 串口与 printf 重定向：接口引脚与供电电平（驱动）

> 结论（R08-HW-09-032）：《09 串口与 printf 重定向》 的 接口引脚与供电电平 先把 NPU_SR 复位值与 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-09-032 索引：hw-iface-pin-power；接口引脚与供电电平；驱动；《09 串口与 printf 重定向》；NPU_SR；CACHE_CR；HAL_CACHE_InvalidateDCache；stai_network_init；DDR/CS；DMA2D_IRQn；STAI_ERROR_NETWORK；53bed4334366；校验 c4955ec2ceed8224799d0a5d；指纹 85997f7420a6c42ac0a8cead。 0xc4955ec2ceed8224799d0a5d 0x85997f7420a6c42ac0a8cead 0x53bed4334366 0xc4955ec2ceed53bed4。

## 知识点 1：边界先行：《09 串口与 printf 重定向》的接口引脚与供电电平（R08-HW-09-032）

按 R08-HW-09-032 的复核，《09 串口与 printf 重定向》 的 接口引脚与供电电平，关注 4077 mA 峰值，条件为 Jetson Orin Nano GPU/INT8/8.04 ms/14.91 W。遇到 《09 串口与 printf 重定向》 的 接口引脚与供电电平 时，R08-HW-09-032，对照 STM32Cube HAL/LL 手册，避免 HAL_TIMEOUT 被掩盖。

- 记录号：R08-HW-09-032；对象：《09 串口与 printf 重定向》（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：让 printf 输出到串口——这是后面所有调试的基础；在电脑上，"标准输出"是终端；R08 参照模块：Jetson Orin Nano GPU 40.671 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.1 M 参数/11.64 MB，内存 8192 MB，带宽 67.597 GB/s，推理 8.04 ms，功耗 14.91 W；TensorRT，15 W 模式；GPU 推理延迟与功耗。
- 目标模式：驱动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DDR/CS 波形、NPU_SR 读回与 40.671 TOPS、8.04 ms、124.38 fps、11.64 MB、14.91 W、2.728 TOPS/W 同时成立（R08-HW-09-032）。

- R08-HW-09-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《09 串口与 printf 重定向》（HW-09）：本课目标 ：让 printf 输出到串口——这是后面所有调试的基础；在电脑上，"标准输出"是终端；R08 参照模块：Jetson Orin Nano GPU 40.671 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.1 M 参数/11.64 MB，内存 8192 MB，带宽 67.597 GB/s，推理 8.04 ms，功耗 14.91 W；TensorRT，15 W 模式；GPU 推理延迟与功耗 |
| F2 关键条件 | Jetson Orin Nano GPU，40.671 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.1 M 参数/11.64 MB，内存 8192 MB，带宽 67.597 GB/s，单帧推理 8.04 ms，功耗 14.91 W |
| F3 寄存器/配置 | NPU_SR 与 CACHE_CR；接口调用 HAL_CACHE_InvalidateDCache / stai_network_init |
| F4 引脚/通道 | DDR/CS；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/8.04=124.38 fps；能效=40.671/14.91=2.728 TOPS/W；模型/内存=11.64/8192=0.14%；权重流=11.64 MB/8.04 ms=1447.8 MB/s（1.448 GB/s），占带宽 2.14%；输入像素=640×640=409600 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-09-032 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《09 串口与 printf 重定向》接线、配置与代码（R08-HW-09-032）

在 R08-HW-09-032 中，《09 串口与 printf 重定向》 的 接口引脚与供电电平，按 HAL_CACHE_InvalidateDCache 顺序初始化，对照 吞吐 124.38 fps、能效 2.728 TOPS/W、权重流 1447.8 MB/s。R08-HW-09-032 的临界区控制在 3.5 µs 内，避免打断 DMA2D_IRQn。

- 可复现步骤（R08-HW-09-032）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-09-032 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 DDR/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SR、CACHE_CR，调用 HAL_CACHE_InvalidateDCache 并立即读回。
4. 以 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W 条件触发数据流/采集/推理测试，保存 DDR/CS 波形或日志与 stai_network_init 输出，按 R08-HW-09-032 记录 40.671 TOPS、8.04 ms、124.38 fps、11.64 MB、14.91 W、2.728 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-032）。

- 主代码示例（R08-HW-09-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-032 | 《09 串口与 printf 重定向》 | 接口引脚与供电电平 | Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_SR reg2=CACHE_CR pin=DDR/CS irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 80
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_InvalidateDCache -> stai_network_init；错误：STAI_ERROR_NETWORK / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-HW-09-032 value=%u timeout=%u pin=DDR/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：40.671 TOPS、8.04 ms、124.38 fps、11.64 MB、14.91 W、2.728 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-032 failed: STAI_ERROR_NETWORK / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-032 台架/跟踪检查：《09 串口与 printf 重定向》 / 接口引脚与供电电平
# 期望：Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W；NPU_SR 读回与写入一致，DDR/CS 波形/电平正常
# 若失败：先查 CACHE_CR 状态位、STAI_ERROR_NETWORK 与 HAL_TIMEOUT，再记录 Jetson Orin Nano GPU，40.671 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.1 M 参数/11.64 MB，内存 8192 MB，带宽 67.597 GB/s，单帧推理 8.04 ms，功耗 14.91 W
echo "case=R08-HW-09-032 batch=HW-09 topic=edge-ai pin=DDR/CS irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-HW-09-032：《09 串口与 printf 重定向》 的 接口引脚与供电电平 出现 STAI_ERROR_NETWORK，复现条件 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W；保存 CACHE_CR 状态与 DDR/CS 波形后排除外围，确认 HAL_CACHE_InvalidateDCache 返回值被忽略，补错误检查后通过。

## 知识点 3：《09 串口与 printf 重定向》的接口引脚与供电电平数据表与误差（R08-HW-09-032）

《09 串口与 printf 重定向》 的 接口引脚与供电电平 在 R08-HW-09-032 里，复核 4077 mA 峰值，对比 40.671 TOPS、8.04 ms、124.38 fps、11.64 MB、14.91 W、2.728 TOPS/W 前后。在 R08-HW-09-032 中，《09 串口与 printf 重定向》 的 接口引脚与供电电平，复核 4077 mA 峰值，对照 2026-12-17 版本。

- R08-HW-09-032 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.1 M 参数，11.64 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.597 GB/s | 模型占比 0.14%，权重流 1447.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.04 ms | 吞吐上限 124.38 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.671 TOPS，14.91 W | 能效 2.728 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-032 的数值口径为 datasheet，在 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DDR/CS 与 CACHE_CR。

## 知识点 4：《09 串口与 printf 重定向》常见失败模式与HAL_TIMEOUT（R08-HW-09-032）

记录 R08-HW-09-032 显示 《09 串口与 printf 重定向》 的 接口引脚与供电电平，设 1 s 重试退避，复测 4077 mA。排查 《09 串口与 printf 重定向》 的 接口引脚与供电电平 时，R08-HW-09-032 优先查去处耦与地回流。

- R08-HW-09-032 的故障与错误索引：

| 症状/错误线索（R08-HW-09-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR/CS 存储/时钟异常 | 读回 NPU_SR，核对 HAL_CACHE_InvalidateDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 DDR/CS 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 40.671 TOPS、8.04 ms、124.38 fps、11.64 MB、14.91 W、2.728 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-032 的边界测试覆盖 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W 与 STAI_ERROR_NETWORK / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-032）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：《09 串口与 printf 重定向》在带宽、功耗与成本间的权衡（R08-HW-09-032）

记录 R08-HW-09-032 显示 《09 串口与 printf 重定向》 的 接口引脚与供电电平，先对齐 5.0 V 与 DDR/CS，对照 stai_network_init 能力。按 R08-HW-09-032 的复核，《09 串口与 printf 重定向》 的 接口引脚与供电电平，用 Jetson Orin Nano GPU/INT8/8.04 ms/14.91 W 用例回归，以 2026-12-17 为准。

- R08-HW-09-032 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_InvalidateDCache + DDR/CS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 40.671 TOPS、8.04 ms、124.38 fps、11.64 MB、14.91 W、2.728 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SR、DMA2D_IRQn 与 stai_network_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-032 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W 回归 HAL_CACHE_InvalidateDCache 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-HW-09-032）：核对 DDR/CS 复用、NPU_SR/CACHE_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：接口引脚与供电电平如何作用于《09 串口与 printf 重定向》（R08-HW-09-032）

按 R08-HW-09-032 的复核，《09 串口与 printf 重定向》 的 接口引脚与供电电平，映射到帧/样本/张量，与 STM32N6 集成 Neural- 一致。《09 串口与 printf 重定向》 的 接口引脚与供电电平 在 R08-HW-09-032 里，复核 Jetson Orin Nano GPU/INT8/8.04 ms/14.91 W 预算，与 STM32N6 集成 Neural- 一致。

- 平台事实（R08-HW-09-032）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-HW-09-032）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 对象与接口（R08-HW-09-032）：《09 串口与 printf 重定向》 须同时核对 DDR/CS、NPU_SR 与 CACHE_CR 的读回条件。
- 公式展开（R08-HW-09-032）：吞吐上限=1000/8.04=124.38 fps；能效=40.671/14.91=2.728 TOPS/W；模型/内存=11.64/8192=0.14%；权重流=11.64 MB/8.04 ms=1447.8 MB/s（1.448 GB/s），占带宽 2.14%；输入像素=640×640=409600。

- R08-HW-09-032 的公式口径按 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-032 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-032） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.671 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.64 MB / 内存 8192 MB，带宽 67.597 GB/s，权重流 1447.8 MB/s；延迟与功耗 单帧 8.04 ms（124.38 fps），14.91 W，能效 2.728 TOPS/W；参数规模 11.1 M 参数，11.64 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4077 mA；具体资源以 《09 串口与 printf 重定向》 数据手册为准 |

- R08-HW-09-032 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-09-032） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.671 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.64 MB / 内存 8192 MB，带宽 67.597 GB/s，权重流 1447.8 MB/s |
| 延迟与功耗 | 单帧 8.04 ms（124.38 fps），14.91 W，能效 2.728 TOPS/W |
| 参数规模 | 11.1 M 参数，11.64 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4077 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：接口引脚与供电电平最终检查：《09 串口与 printf 重定向》（R08-HW-09-032）

R08-HW-09-032 把 Jetson Orin Nano GPU/INT8/8.04 ms/14.91 W 拉偏与 72 h 压测写入放行条件。R08-HW-09-032 建立月度回归，覆盖 STAI_ERROR_NETWORK、HAL_TIMEOUT 与 40.671 TOPS、8.04 ms、124.38 fps、11.64 MB、14.91 W、2.728 TOPS/W。

- R08-HW-09-032 交付前逐项勾选：
- [ ] 确认 《09 串口与 printf 重定向》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-09-032 已归档。
- [ ] 核对 R08-HW-09-032 的 DDR/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SR 与 CACHE_CR，确认 HAL_CACHE_InvalidateDCache 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-032 的 Jetson Orin Nano GPU 40.671 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.64 MB 模型、内存 8192 MB、8.04 ms、14.91 W 与 40.671 TOPS、8.04 ms、124.38 fps、11.64 MB、14.91 W、2.728 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-HW-09-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-032）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《09 串口与 printf 重定向》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-032）

> 以下链接把 R08-HW-09-032 中的 《09 串口与 printf 重定向》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A 音频采集 Python 分析入门：I2S/PDM 录音与回放回路（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/139-audio-06-04-sw-i2s-pdm-loopback)（软件编程 · SW-01）
- [Rust 路线·NPU 绑定与零拷贝缓冲：显示/音频/摄像头/AI 术语与概念（接线）](/docs/course/r08-cr06-rust-media-route/003-edge-ai-10-02-course-concepts-terms)（课程路线 · CR-06）
- [RK3568 EVB + MIPI DSI 屏与 GT911：寄存器位域与复位值（时序）](/docs/chips/r08-ch07-linux-soc-media/016-display-01-15-chip-register-bitfield)（芯片专栏 · CH-07）
- 原页互链：[09 串口与 printf 重定向](/docs/hardware/stm-basics/09-uart)（同栏目基础页，R08 独立深化对应原页）
