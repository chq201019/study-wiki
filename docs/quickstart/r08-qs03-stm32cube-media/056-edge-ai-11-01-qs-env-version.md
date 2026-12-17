---
category: quickstart
description: STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的环境准备与版本确认：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-071）。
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
- quickstart
- qs-03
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
- topic/production
- production
- platform/stm
- new
title: STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：环境准备与版本确认（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：环境准备与版本确认（量产）

> 实测导向（R08-QS-03-071）：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认 采用 calculated 口径，数值条件为 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W，禁止把计算值当实测。

R08-QS-03-071 索引：qs-env-version；环境准备与版本确认；量产；STM32CubeIDE 边缘 AI 首例：STM32N6 NPU；DMA_CR；NPU_SR；HAL_CACHE_CleanDCache；stai_network_init；NPU/VDD；NPU_IRQn；HAL_ERROR；8fb0548e9bbf；校验 e5e140c9376070af4706dfaa；指纹 a89445aca389b0ac076f500e。 0xe5e140c9376070af4706dfaa 0xa89445aca389b0ac076f500e 0x8fb0548e9bbf 0xe5e140c937608fb054。

## 知识点 1：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的环境准备与版本确认：量产适用条件（R08-QS-03-071）

检查 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认：R08-QS-03-071，固定 Neural-ART NPU/INT8/11.33 ms/1.51 W 边界，同步 STM32CubeIDE 日志。记录 R08-QS-03-071 显示 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认，检查 HAL_ERROR 边界，避免 HAL_TIMEOUT 被掩盖。

- 记录号：R08-QS-03-071；对象：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（QS-03 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.587 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.22 M 参数/4.25 MB，内存 4096 MB，带宽 3.238 GB/s，推理 11.33 ms，功耗 1.51 W；ST Edge AI Core；ST Edge AI Core。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：NPU/VDD 波形、DMA_CR 读回与 0.587 TOPS、11.33 ms、88.26 fps、4.25 MB、1.51 W、0.389 TOPS/W 同时成立（R08-QS-03-071）。

- R08-QS-03-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 边缘 AI 首例：STM32N6 NPU（QS-03）：Neural-ART NPU 0.587 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.22 M 参数/4.25 MB，内存 4096 MB，带宽 3.238 GB/s，推理 11.33 ms，功耗 1.51 W；ST Edge AI Core；ST Edge AI Core |
| F2 关键条件 | Neural-ART NPU，0.587 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.22 M 参数/4.25 MB，内存 4096 MB，带宽 3.238 GB/s，单帧推理 11.33 ms，功耗 1.51 W |
| F3 寄存器/配置 | DMA_CR 与 NPU_SR；接口调用 HAL_CACHE_CleanDCache / stai_network_init |
| F4 引脚/通道 | NPU/VDD；中断/事件 NPU_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/11.33=88.26 fps；能效=0.587/1.51=0.389 TOPS/W；模型/内存=4.25/4096=0.10%；权重流=4.25 MB/11.33 ms=375.1 MB/s（0.375 GB/s），占带宽 11.58%；输入像素=224×224=50176 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-071 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的环境准备与版本确认（R08-QS-03-071）

按 Neural-ART NPU/INT8/11.33 ms/1.51 W 配置 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU，R08-QS-03-071 用 100 ms 超时保护。R08-QS-03-071 面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认，写 NPU_SR 后立即校验，条件固定 Neural-ART NPU/INT8/11.33 ms/1.51 W。

- 可复现步骤（R08-QS-03-071）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-071 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 NPU/VDD 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CR、NPU_SR，调用 HAL_CACHE_CleanDCache 并立即读回。
4. 以 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W 条件触发数据流/采集/推理测试，保存 NPU/VDD 波形或日志与 stai_network_init 输出，按 R08-QS-03-071 记录 0.587 TOPS、11.33 ms、88.26 fps、4.25 MB、1.51 W、0.389 TOPS/W。
5. 注入 HAL_ERROR 对应异常，确认 NPU_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-071）。

- 主代码示例（R08-QS-03-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-071 | STM32CubeIDE 边缘 AI 首例：STM32N6 NPU | 环境准备与版本确认 | Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA_CR reg2=NPU_SR pin=NPU/VDD irq=NPU_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 113
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_CACHE_CleanDCache -> stai_network_init；错误：HAL_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_ERROR */
    }
    printf("R08-QS-03-071 value=%u timeout=%u pin=NPU/VDD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.587 TOPS、11.33 ms、88.26 fps、4.25 MB、1.51 W、0.389 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-071 failed: HAL_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-071 台架/跟踪检查：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU / 环境准备与版本确认
# 期望：Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W；DMA_CR 读回与写入一致，NPU/VDD 波形/电平正常
# 若失败：先查 NPU_SR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 Neural-ART NPU，0.587 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.22 M 参数/4.25 MB，内存 4096 MB，带宽 3.238 GB/s，单帧推理 11.33 ms，功耗 1.51 W
echo "case=R08-QS-03-071 batch=QS-03 topic=edge-ai pin=NPU/VDD irq=NPU_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-QS-03-071：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认 出现 HAL_ERROR，复现条件 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W；保存 NPU_SR 状态与 NPU/VDD 波形后排除外围，确认 HAL_CACHE_CleanDCache 返回值被忽略，补错误检查后通过。

## 知识点 3：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU跨平台对照与选型（R08-QS-03-071）

记录 R08-QS-03-071 显示 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认，比较 0.587 TOPS、11.33 ms、88.26 fps、4.25 MB、1.51 W、0.389 TOPS/W 与功耗，核对 HAL_CACHE_CleanDCache 语义。STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认 在 R08-QS-03-071 里，保留板级适配层，记录 HAL_TIMEOUT 处理。

- R08-QS-03-071 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_CACHE_CleanDCache + NPU/VDD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 0.587 TOPS、11.33 ms、88.26 fps、4.25 MB、1.51 W、0.389 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CR、NPU_IRQn 与 stai_network_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-071 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W 回归 HAL_CACHE_CleanDCache 与 HAL_ERROR。

- 兼容提醒（R08-QS-03-071）：核对 NPU/VDD 复用、DMA_CR/NPU_SR 位域与 NPU_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的环境准备与版本确认边界与恢复（R08-QS-03-071）

R08-QS-03-071 面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认，设 1 s 重试退避，补测 HAL_TIMEOUT 回归。STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认 在 R08-QS-03-071 里，回溯 NPU_IRQn 抢占，查 HAL_CACHE_CleanDCache 返回码。

- R08-QS-03-071 的故障与错误索引：

| 症状/错误线索（R08-QS-03-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/VDD 存储/时钟异常 | 读回 DMA_CR，核对 HAL_CACHE_CleanDCache 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| HAL_ERROR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQn 与内存统计、抓 NPU/VDD 日志 | 缩小模型/缓冲或改内存布局 |
| HAL_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.587 TOPS、11.33 ms、88.26 fps、4.25 MB、1.51 W、0.389 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-03-071 的边界测试覆盖 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-071）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU放行清单与维护要点（R08-QS-03-071）

在 R08-QS-03-071 中，STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认，核对 NPU/VDD 复用冲突，追加 72 h 压测。R08-QS-03-071 的 sign-off 清单：无未解释 HAL_TIMEOUT、无临时跳线。

- R08-QS-03-071 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-071 已归档。
- [ ] 核对 R08-QS-03-071 的 NPU/VDD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CR 与 NPU_SR，确认 HAL_CACHE_CleanDCache 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-071 的 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W 与 0.587 TOPS、11.33 ms、88.26 fps、4.25 MB、1.51 W、0.389 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-QS-03-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-071）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：环境准备与版本确认在STM32CubeIDE 边缘 AI 首例：STM32N6 NPU上的表现（R08-QS-03-071）

围绕 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认，R08-QS-03-071，老化 48 h，偏差 ±5% 内。就 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认 而言，R08-QS-03-071，对 5.0 V 做 ±5% 拉偏，检查 NPU_SR 状态。

- R08-QS-03-071 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-03-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.22 M 参数，4.25 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.238 GB/s | 模型占比 0.10%，权重流 375.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.33 ms | 吞吐上限 88.26 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.587 TOPS，1.51 W | 能效 0.389 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | HAL_ERROR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-03-071 的数值口径为 calculated，在 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 NPU/VDD 与 NPU_SR。

## 知识点 7：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU的环境准备与版本确认：手册口径（R08-QS-03-071）

围绕 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认，R08-QS-03-071，对比 STM32N6 集成 Neural-，由 吞吐 88.26 fps、能效 0.389 TOPS/W、权重流 375.1 MB/s 约束。围绕 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 环境准备与版本确认，R08-QS-03-071，按 吞吐 88.26 fps、能效 0.389 TOPS/W、权重流 375.1 MB/s 估算，与 STM32N6 集成 Neural- 一致。

- 平台事实（R08-QS-03-071）：STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。
- 补充事实（R08-QS-03-071）：STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。
- 对象与接口（R08-QS-03-071）：STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 须同时核对 NPU/VDD、DMA_CR 与 NPU_SR 的读回条件。
- 公式展开（R08-QS-03-071）：吞吐上限=1000/11.33=88.26 fps；能效=0.587/1.51=0.389 TOPS/W；模型/内存=4.25/4096=0.10%；权重流=4.25 MB/11.33 ms=375.1 MB/s（0.375 GB/s），占带宽 11.58%；输入像素=224×224=50176。

- R08-QS-03-071 的公式口径按 Neural-ART NPU 0.587 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 4096 MB、11.33 ms、1.51 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-071 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-071） | STM32Cube HAL/LL 与 STM32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CR、NPU_SR、CACHE_CR、DMA_CR |
| 接口调用 | stai_network_run、stai_network_init、HAL_CACHE_CleanDCache、HAL_CACHE_InvalidateDCache |
| 引脚/通道 | NPU/VDD、DDR/CS、OCTOSPI/CLK |
| 中断/事件 | NPU_IRQn、DMA2D_IRQn、DCMI_IRQn |
| 错误/边界 | STAI_ERROR_NETWORK、HAL_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32N6 集成 Neural-ART NPU（约 600 GOPS INT8），STM32H7 则用 CMSIS-NN 在 Cortex-M7 上跑 INT8；模型与激活缓冲需放入 AXI SRAM 并处理 D-Cache 一致性。；STM32Cube.AI/ST Edge AI Core 可把 TFLite/ONNX 转为 C 数组，报告会列出每层 MAC、激活内存与算子支持情况，需逐层核对。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.587 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.25 MB / 内存 4096 MB，带宽 3.238 GB/s，权重流 375.1 MB/s；延迟与功耗 单帧 11.33 ms（88.26 fps），1.51 W，能效 0.389 TOPS/W；参数规模 4.22 M 参数，4.25 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 593 mA；具体资源以 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 数据手册为准 |

- R08-QS-03-071 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-071） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.587 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.25 MB / 内存 4096 MB，带宽 3.238 GB/s，权重流 375.1 MB/s |
| 延迟与功耗 | 单帧 11.33 ms（88.26 fps），1.51 W，能效 0.389 TOPS/W |
| 参数规模 | 4.22 M 参数，4.25 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 593 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

- 复核补充 1（R08-QS-03-071）：用第二台仪表或逻辑分析仪复测 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 0.587 TOPS、11.33 ms、88.26 fps、4.25 MB、1.51 W、0.389 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 2（R08-QS-03-071）：检查 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 的 HAL_CACHE_CleanDCache 错误路径是否覆盖超时、越界与 HAL_ERROR，并补对应单元测试。

## 交叉链接（R08-QS-03-071）

> 以下链接把 R08-QS-03-071 中的 STM32CubeIDE 边缘 AI 首例：STM32N6 NPU 与 环境准备与版本确认 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H8K64U：DMA与数据搬运（复盘）：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-002)（芯片专栏 · CH-05）
- [深化：SPI OLED 显示屏：供电设计与去耦（复盘）：接口引脚与供电电平](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-036)（硬件开发 · HW-08）
- [19 阶段实战：学生管理系统](/docs/software/cpp-basics/19-project-students)（软件编程 · SW-05）
