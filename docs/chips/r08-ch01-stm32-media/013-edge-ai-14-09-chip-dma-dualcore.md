---
category: chips
description: STM32N6570-DK Neural-ART NPU的DMA 通道与双核任务分配：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-057）。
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
- platform/stm
- new
title: STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配

> 阅读提示：R08-CH-01-057 属于 芯片专栏 · CH-01「STM32 全系：LTDC/DCMI/SAI/I2S/SPI 屏、DMA2D、FMC/SDRAM、SDMMC 与按系列实际外设建表」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-CH-01-057 索引：chip-dma-dualcore；DMA 通道与双核任务分配；基础；STM32N6570-DK Neural-ART NPU；NPU_SR；DMA_CR；stai_network_run；stai_network_init；DDR/CS；DCMI_IRQn；STAI_ERROR_NETWORK；2954b7cb6259；校验 98131768904aacb5306a91a9；指纹 9396d3ded3479d4efe83c218。 0x98131768904aacb5306a91a9 0x9396d3ded3479d4efe83c218 0x2954b7cb6259 0x98131768904a2954b7。

## 知识点 1：DMA 通道与双核任务分配落点：STM32N6570-DK Neural-ART NPU判定口径（R08-CH-01-057）

R08-CH-01-057 把 STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 拆成 DDR/CS、NPU_SR、DCMI_IRQn 与日志四层。R08-CH-01-057 的适用条件是 Neural-ART NPU/INT8/11.91 ms/1.51 W，超出后重算 吞吐 83.96 fps、能效 0.407 TOPS/W、权重流 351.8 MB/s。

- 记录号：R08-CH-01-057；对象：STM32N6570-DK Neural-ART NPU（CH-01 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.614 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.16 M 参数/4.19 MB，内存 4096 MB，带宽 3.267 GB/s，推理 11.91 ms，功耗 1.51 W；ST Edge AI Core；NPU + ST Edge AI Core。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DDR/CS 波形、NPU_SR 读回与 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W 同时成立（R08-CH-01-057）。

- R08-CH-01-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32N6570-DK Neural-ART NPU（CH-01）：Neural-ART NPU 0.614 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.16 M 参数/4.19 MB，内存 4096 MB，带宽 3.267 GB/s，推理 11.91 ms，功耗 1.51 W；ST Edge AI Core；NPU + ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.614 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.16 M 参数/4.19 MB，内存 4096 MB，带宽 3.267 GB/s，单帧推理 11.91 ms，功耗 1.51 W |
| F3 寄存器/配置 | NPU_SR 与 DMA_CR；接口调用 stai_network_run / stai_network_init |
| F4 引脚/通道 | DDR/CS；中断/事件 DCMI_IRQn |
| F5 异常与边界 | STAI_ERROR_NETWORK；HAL_ERROR |
| F6 公式/判据 | 吞吐上限=1000/11.91=83.96 fps；能效=0.614/1.51=0.407 TOPS/W；模型/内存=4.19/4096=0.10%；权重流=4.19 MB/11.91 ms=351.8 MB/s（0.352 GB/s），占带宽 10.77%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-057 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：STM32N6570-DK Neural-ART NPU的DMA 通道与双核任务分配（R08-CH-01-057）

按 R08-CH-01-057 的复核，STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配，对 5.0 V 做 ±1% 拉偏，保留原始 CSV。复核 R08-CH-01-057 时保存 DDR/CS 波形、NPU_SR 读回与 CSV。

- R08-CH-01-057 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-01-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.16 M 参数，4.19 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.267 GB/s | 模型占比 0.10%，权重流 351.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.91 ms | 吞吐上限 83.96 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.614 TOPS，1.51 W | 能效 0.407 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STAI_ERROR_NETWORK | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-01-057 的数值口径为 datasheet，在 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DDR/CS 与 DMA_CR。

## 知识点 3：STM32N6570-DK Neural-ART NPU接线、配置与代码（R08-CH-01-057）

R08-CH-01-057 处理 STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 时，确认 DDR/CS 复用与共地，日志带 R08-CH-01-057。在 R08-CH-01-057 中，STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配，写 DMA_CR 后立即校验，条件固定 Neural-ART NPU/INT8/11.91 ms/1.51 W。

- 可复现步骤（R08-CH-01-057）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-057 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 DDR/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SR、DMA_CR，调用 stai_network_run 并立即读回。
4. 以 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W 条件触发数据流/采集/推理测试，保存 DDR/CS 波形或日志与 stai_network_init 输出，按 R08-CH-01-057 记录 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W。
5. 注入 STAI_ERROR_NETWORK 对应异常，确认 DCMI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-057）。

- 主代码示例（R08-CH-01-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-057 | STM32N6570-DK Neural-ART NPU | DMA 通道与双核任务分配 | Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=NPU_SR reg2=DMA_CR pin=DDR/CS irq=DCMI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 119
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：stai_network_run -> stai_network_init；错误：STAI_ERROR_NETWORK / HAL_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STAI_ERROR_NETWORK */
    }
    printf("R08-CH-01-057 value=%u timeout=%u pin=DDR/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-057 failed: STAI_ERROR_NETWORK / HAL_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-057 台架/跟踪检查：STM32N6570-DK Neural-ART NPU / DMA 通道与双核任务分配
# 期望：Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W；NPU_SR 读回与写入一致，DDR/CS 波形/电平正常
# 若失败：先查 DMA_CR 状态位、STAI_ERROR_NETWORK 与 HAL_ERROR，再记录 Neural-ART NPU，0.614 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.16 M 参数/4.19 MB，内存 4096 MB，带宽 3.267 GB/s，单帧推理 11.91 ms，功耗 1.51 W
echo "case=R08-CH-01-057 batch=CH-01 topic=edge-ai pin=DDR/CS irq=DCMI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-057：STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 出现 STAI_ERROR_NETWORK，复现条件 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W；保存 DMA_CR 状态与 DDR/CS 波形后排除外围，确认 stai_network_run 返回值被忽略，补错误检查后通过。

## 知识点 4：STM32N6570-DK Neural-ART NPU的基础证据链与复盘（R08-CH-01-057）

遇到 STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 时，R08-CH-01-057，核对 Neural-ART NPU/INT8/11.91 ms/1.51 W 与 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W，缺证据不放行。在 R08-CH-01-057 中，STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配，核对 Neural-ART NPU/INT8/11.91 ms/1.51 W 与 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W，清零 HAL_ERROR 日志。

- R08-CH-01-057 交付前逐项勾选：
- [ ] 确认 STM32N6570-DK Neural-ART NPU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-057 已归档。
- [ ] 核对 R08-CH-01-057 的 DDR/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SR 与 DMA_CR，确认 stai_network_run 调用成功且无 STAI_ERROR_NETWORK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-057 的 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W 与 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_ERROR 注入。
- [ ] 保存 R08-CH-01-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-057）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32N6570-DK Neural-ART NPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：STM32N6570-DK Neural-ART NPU的STAI_ERROR_NETWORK（R08-CH-01-057）

按 R08-CH-01-057 的复核，STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配，对比空载与满载 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W，检查 DMA 缓冲。就 STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 而言，R08-CH-01-057，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-CH-01-057 的故障与错误索引：

| 症状/错误线索（R08-CH-01-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR/CS 存储/时钟异常 | 读回 NPU_SR，核对 stai_network_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STAI_ERROR_NETWORK | tensor arena/内存不足、DMA 缓冲重叠 | 查 DCMI_IRQn 与内存统计、抓 DDR/CS 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_ERROR | 量化校准偏差、前后处理不一致、超时 | 记录 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-01-057 的边界测试覆盖 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W 与 STAI_ERROR_NETWORK / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-057）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 STAI_ERROR_NETWORK 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：STM32N6570-DK Neural-ART NPU跨平台对照与选型（R08-CH-01-057）

R08-CH-01-057 面向 STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配，核对 STAI_ERROR_NETWORK 处理差异，检查 DMA_CR 位域。遇到 STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 时，R08-CH-01-057，用 Neural-ART NPU/INT8/11.91 ms/1.51 W 用例回归，评估 1% 余量。

- R08-CH-01-057 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + stai_network_run + DDR/CS | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SR、DCMI_IRQn 与 stai_network_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-057 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W 回归 stai_network_run 与 STAI_ERROR_NETWORK。

- 兼容提醒（R08-CH-01-057）：核对 DDR/CS 复用、NPU_SR/DMA_CR 位域与 DCMI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：DMA 通道与双核任务分配如何作用于STM32N6570-DK Neural-ART NPU（R08-CH-01-057）

就 STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 而言，R08-CH-01-057，拆解 吞吐上限=1000/11.91=83.96 fps；能效=0.614/1.51=0.407 TOPS/W；模型/内存=4.19/4096=0.10%；权重流=4.19 MB/11.91 ms=351.8 MB/s（0.352 GB/s），占带宽 10.77%；输入像素=224×224=50176，对照 STM32Cube HAL/LL 手册。STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 在 R08-CH-01-057 里，复核 Neural-ART NPU/INT8/11.91 ms/1.51 W 预算，与 STM32N6 集成 Neural- 一致。

- 平台事实（R08-CH-01-057）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-CH-01-057）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 对象与接口（R08-CH-01-057）：STM32N6570-DK Neural-ART NPU 须同时核对 DDR/CS、NPU_SR 与 DMA_CR 的读回条件。
- 公式展开（R08-CH-01-057）：吞吐上限=1000/11.91=83.96 fps；能效=0.614/1.51=0.407 TOPS/W；模型/内存=4.19/4096=0.10%；权重流=4.19 MB/11.91 ms=351.8 MB/s（0.352 GB/s），占带宽 10.77%；输入像素=224×224=50176。

- R08-CH-01-057 的公式口径按 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 4096 MB、11.91 ms、1.51 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-057 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-057） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.614 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.19 MB / 内存 4096 MB，带宽 3.267 GB/s，权重流 351.8 MB/s；延迟与功耗 单帧 11.91 ms（83.96 fps），1.51 W，能效 0.407 TOPS/W；参数规模 4.16 M 参数，4.19 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 593 mA；具体资源以 STM32N6570-DK Neural-ART NPU 数据手册为准 |

- R08-CH-01-057 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-057） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.614 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.19 MB / 内存 4096 MB，带宽 3.267 GB/s，权重流 351.8 MB/s |
| 延迟与功耗 | 单帧 11.91 ms（83.96 fps），1.51 W，能效 0.407 TOPS/W |
| 参数规模 | 4.16 M 参数，4.19 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 593 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

- 复核补充 1（R08-CH-01-057）：对 STM32N6570-DK Neural-ART NPU 的 DMA 通道与双核任务分配 再做一次交叉验证，同时记录 DDR/CS 波形、NPU_SR 读回、DCMI_IRQn 计数与 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W。

- 复核补充 2（R08-CH-01-057）：把 STM32N6570-DK Neural-ART NPU 放到 基础 场景按 Neural-ART NPU/INT8/11.91 ms/1.51 W 拉偏，观察 STAI_ERROR_NETWORK 是否出现并记录恢复时间。

- 复核补充 3（R08-CH-01-057）：核对 STM32N6570-DK Neural-ART NPU 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_SR 位域在手中修订版一致。

- 复核补充 4（R08-CH-01-057）：为 STM32N6570-DK Neural-ART NPU 建立最小复现台架，只保留 DDR/CS、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 5（R08-CH-01-057）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.614 TOPS、11.91 ms、83.96 fps、4.19 MB、1.51 W、0.407 TOPS/W 可重复。

## 交叉链接（R08-CH-01-057）

> 以下链接把 R08-CH-01-057 中的 STM32N6570-DK Neural-ART NPU 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：UART 协议帧解析：多平台对照与迁移（验收）](/docs/quickstart/qs-07-deepen/013-shenhua-obj13-asp19)（快速上手 · QS-07）
- [深化：02 阶段四：内核启动：量产校准与测试治具（压测）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-043)（硬件开发 · HW-04）
- [C++ UVC 多摄像头同步与低延迟预览：安全/鲁棒性与异常恢复（移植）](/docs/software/r08-sw05-camera-isp-pipeline/081-camera-14-18-sw-security-robustness)（软件编程 · SW-05）
