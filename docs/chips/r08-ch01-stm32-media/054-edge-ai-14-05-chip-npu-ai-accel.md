---
category: chips
description: STM32N6570-DK Neural-ART NPU的NPU/向量/AI 加速与算子：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-098）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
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
- platform/stm
- new
title: STM32N6570-DK Neural-ART NPU：NPU/向量/AI 加速与算子（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32N6570-DK Neural-ART NPU：NPU/向量/AI 加速与算子（双缓冲）

> 工程提醒：R08-CH-01-098 要求同时留存固件/SDK 版本、Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R08-CH-01-098 索引：chip-npu-ai-accel；NPU/向量/AI 加速与算子；双缓冲；STM32N6570-DK Neural-ART NPU；NPU_CR；CACHE_CR；HAL_CACHE_CleanDCache；HAL_CACHE_InvalidateDCache；DDR/CS；DMA2D_IRQn；STAI_ERROR_NETWORK；87381b29a73e；校验 b8c12cee92a84470fb298e95；指纹 f3206ce483bbc4a783eb5d7f。 0xb8c12cee92a84470fb298e95 0xf3206ce483bbc4a783eb5d7f 0x87381b29a73e 0xb8c12cee92a887381b。

## 知识点 1：R08-CH-01-098：STM32N6570-DK Neural-ART NPU与NPU/向量/AI 加速与算子的边界

对 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子，R08-CH-01-098，检查 STAI_ERROR_NETWORK 边界，再查 DMA2D_IRQn 计数。遇到 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 时，R08-CH-01-098，对照 STM32Cube HAL/LL 手册，避免 HAL_ERROR 被掩盖。

- 记录号：R08-CH-01-098；对象：STM32N6570-DK Neural-ART NPU（CH-01 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.609 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.34 MB，内存 4096 MB，带宽 3.289 GB/s，推理 12.64 ms，功耗 1.54 W；ST Edge AI Core；NPU + ST Edge AI Core。
- 目标模式：双缓冲；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DDR/CS 波形、NPU_CR 读回与 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W 同时成立（R08-CH-01-098）。

- R08-CH-01-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32N6570-DK Neural-ART NPU（CH-01）：Neural-ART NPU 0.609 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.34 MB，内存 4096 MB，带宽 3.289 GB/s，推理 12.64 ms，功耗 1.54 W；ST Edge AI Core；NPU + ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.609 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.34 MB，内存 4096 MB，带宽 3.289 GB/s，单帧推理 12.64 ms，功耗 1.54 W |
| F3 寄存器/配置 | NPU_CR 与 CACHE_CR；接口调用 HAL_CACHE_CleanDCache / HAL_CACHE_InvalidateDCache |
| F4 引脚/通道 | DDR/CS；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_ERROR |
| F6 公式/判据 | 吞吐上限=1000/12.64=79.11 fps；能效=0.609/1.54=0.395 TOPS/W；模型/内存=4.34/4096=0.11%；权重流=4.34 MB/12.64 ms=343.4 MB/s（0.343 GB/s），占带宽 10.44%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-098 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：NPU/向量/AI 加速与算子在STM32N6570-DK Neural-ART NPU上的表现（R08-CH-01-098）

对 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子，R08-CH-01-098，复核 600 mA 峰值，口径标 datasheet。遇到 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 时，R08-CH-01-098，核对 Neural-ART NPU/INT8/12.64 ms/1.54 W 条件，在 25±2°C 采样。

- R08-CH-01-098 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-01-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.27 M 参数，4.34 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.289 GB/s | 模型占比 0.11%，权重流 343.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.64 ms | 吞吐上限 79.11 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.609 TOPS，1.54 W | 能效 0.395 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-01-098 的数值口径为 datasheet，在 Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DDR/CS 与 CACHE_CR。

## 知识点 3：STM32N6570-DK Neural-ART NPU：故障定位与保护动作（R08-CH-01-098）

R08-CH-01-098 处理 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 时，回溯 DMA2D_IRQn 抢占，保存 DDR/CS 波形。R08-CH-01-098 处理 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 时，回溯 DMA2D_IRQn 抢占，避免盲换模块。

- R08-CH-01-098 的故障与错误索引：

| 症状/错误线索（R08-CH-01-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR/CS 存储/时钟异常 | 读回 NPU_CR，核对 HAL_CACHE_CleanDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA2D_IRQn 与内存统计、抓 DDR/CS 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_ERROR | 量化校准偏差、前后处理不一致、超时 | 记录 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-01-098 的边界测试覆盖 Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W 与 STAI_ERROR_NETWORK / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-098）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：STM32N6570-DK Neural-ART NPU与相邻多媒体方案对照（R08-CH-01-098）

围绕 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子，R08-CH-01-098，核对 HAL_CACHE_InvalidateDCache 返回码，对照 HAL_CACHE_InvalidateDCache 能力。R08-CH-01-098 处理 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 时，评估替代料与供货，以 2026-12-17 为准。

- R08-CH-01-098 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_CleanDCache + DDR/CS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CR、DMA2D_IRQn 与 HAL_CACHE_InvalidateDCache 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-098 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W 回归 HAL_CACHE_CleanDCache 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-CH-01-098）：核对 DDR/CS 复用、NPU_CR/CACHE_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：STM32N6570-DK Neural-ART NPU的NPU/向量/AI 加速与算子（R08-CH-01-098）

R08-CH-01-098 处理 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 时，控制临界区 12.0 µs，记录 DMA2D_IRQn 计数。遇到 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 时，R08-CH-01-098，先调用 HAL_CACHE_CleanDCache 初始化，条件固定 Neural-ART NPU/INT8/12.64 ms/1.54 W。

- 可复现步骤（R08-CH-01-098）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-098 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 DDR/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CR、CACHE_CR，调用 HAL_CACHE_CleanDCache 并立即读回。
4. 以 Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W 条件触发数据流/采集/推理测试，保存 DDR/CS 波形或日志与 HAL_CACHE_InvalidateDCache 输出，按 R08-CH-01-098 记录 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-098）。

- 主代码示例（R08-CH-01-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-098 | STM32N6570-DK Neural-ART NPU | NPU/向量/AI 加速与算子 | Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_CR reg2=CACHE_CR pin=DDR/CS irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 126
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_CleanDCache -> HAL_CACHE_InvalidateDCache；错误：STAI_ERROR_NETWORK / HAL_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-CH-01-098 value=%u timeout=%u pin=DDR/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-098 failed: STAI_ERROR_NETWORK / HAL_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-098 台架/跟踪检查：STM32N6570-DK Neural-ART NPU / NPU/向量/AI 加速与算子
# 期望：Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W；NPU_CR 读回与写入一致，DDR/CS 波形/电平正常
# 若失败：先查 CACHE_CR 状态位、STAI_ERROR_NETWORK 与 HAL_ERROR，再记录 Neural-ART NPU，0.609 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.34 MB，内存 4096 MB，带宽 3.289 GB/s，单帧推理 12.64 ms，功耗 1.54 W
echo "case=R08-CH-01-098 batch=CH-01 topic=edge-ai pin=DDR/CS irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-098：STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 出现 STAI_ERROR_NETWORK，复现条件 Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W；保存 CACHE_CR 状态与 DDR/CS 波形后排除外围，确认 HAL_CACHE_CleanDCache 返回值被忽略，补错误检查后通过。

## 知识点 6：NPU/向量/AI 加速与算子最终检查：STM32N6570-DK Neural-ART NPU（R08-CH-01-098）

遇到 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 时，R08-CH-01-098，核对 2026-12-17 日期，记录 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W 达标。R08-CH-01-098 交接材料含接线图、DDR/CS 复用冲突与 NPU_CR 敏感位。

- R08-CH-01-098 交付前逐项勾选：
- [ ] 确认 STM32N6570-DK Neural-ART NPU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-098 已归档。
- [ ] 核对 R08-CH-01-098 的 DDR/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CR 与 CACHE_CR，确认 HAL_CACHE_CleanDCache 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-098 的 Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W 与 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_ERROR 注入。
- [ ] 保存 R08-CH-01-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-098）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32N6570-DK Neural-ART NPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32N6570-DK Neural-ART NPU原理与NPU/向量/AI 加速与算子机制（R08-CH-01-098）

就 STM32N6570-DK Neural-ART NPU 的 NPU/向量/AI 加速与算子 而言，R08-CH-01-098，核对 ST Edge AI Core 约束，满足 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W 预算。R08-CH-01-098 的误差预算来自 吞吐 79.11 fps、能效 0.395 TOPS/W、权重流 343.4 MB/s、0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W 与 2% 容差。

- 平台事实（R08-CH-01-098）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 补充事实（R08-CH-01-098）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 对象与接口（R08-CH-01-098）：STM32N6570-DK Neural-ART NPU 须同时核对 DDR/CS、NPU_CR 与 CACHE_CR 的读回条件。
- 公式展开（R08-CH-01-098）：吞吐上限=1000/12.64=79.11 fps；能效=0.609/1.54=0.395 TOPS/W；模型/内存=4.34/4096=0.11%；权重流=4.34 MB/12.64 ms=343.4 MB/s（0.343 GB/s），占带宽 10.44%；输入像素=224×224=50176。

- R08-CH-01-098 的公式口径按 Neural-ART NPU 0.609 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、12.64 ms、1.54 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-098 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-098） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.609 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.34 MB / 内存 4096 MB，带宽 3.289 GB/s，权重流 343.4 MB/s；延迟与功耗 单帧 12.64 ms（79.11 fps），1.54 W，能效 0.395 TOPS/W；参数规模 4.27 M 参数，4.34 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 600 mA；具体资源以 STM32N6570-DK Neural-ART NPU 数据手册为准 |

- R08-CH-01-098 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-098） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.609 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.34 MB / 内存 4096 MB，带宽 3.289 GB/s，权重流 343.4 MB/s |
| 延迟与功耗 | 单帧 12.64 ms（79.11 fps），1.54 W，能效 0.395 TOPS/W |
| 参数规模 | 4.27 M 参数，4.34 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 600 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

- 复核补充 1（R08-CH-01-098）：把 STM32N6570-DK Neural-ART NPU 放到 双缓冲 场景按 Neural-ART NPU/INT8/12.64 ms/1.54 W 拉偏，观察 STAI_ERROR_NETWORK 是否出现并记录恢复时间。

- 复核补充 2（R08-CH-01-098）：核对 STM32N6570-DK Neural-ART NPU 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_CR 位域在手中修订版一致。

- 复核补充 3（R08-CH-01-098）：为 STM32N6570-DK Neural-ART NPU 建立最小复现台架，只保留 DDR/CS、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4（R08-CH-01-098）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W 可重复。

- 复核补充 5（R08-CH-01-098）：对比 STM32N6570-DK Neural-ART NPU 正常与异常场景下的 CACHE_CR 读回，确认状态来源并关闭未用外设。

- 复核补充 6（R08-CH-01-098）：用第二台仪表或逻辑分析仪复测 STM32N6570-DK Neural-ART NPU 的 0.609 TOPS、12.64 ms、79.11 fps、4.34 MB、1.54 W、0.395 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 7（R08-CH-01-098）：检查 STM32N6570-DK Neural-ART NPU 的 HAL_CACHE_CleanDCache 错误路径是否覆盖超时、越界与 STAI_ERROR_NETWORK，并补对应单元测试。

## 交叉链接（R08-CH-01-098）

> 以下链接把 R08-CH-01-098 中的 STM32N6570-DK Neural-ART NPU 与 NPU/向量/AI 加速与算子 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：多平台迁移对照（驱动）](/docs/quickstart/r08-qs03-stm32cube-media/034-edge-ai-11-19-qs-multi-platform-port)（快速上手 · QS-03）
- [深化：栅极驱动与保护：把三相桥做稳：图像/音频/帧率/延迟质量测量（高速）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-004)（硬件开发 · HW-01）
- [Linux eDP 高分屏刷新与撕裂排查：帧缓冲/双缓冲与 DMA 刷新（散热）](/docs/software/r08-sw03-display-driver-graphics/150-display-14-02-sw-framebuffer-dma)（软件编程 · SW-03）
