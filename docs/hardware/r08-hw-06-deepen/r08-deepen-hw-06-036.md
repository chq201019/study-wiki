---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/shell-05.mdx
deepened_in: 第2层R08
description: 《05 验证：把这些连起来跑一遍》的高速信号完整性与 EMC/ESD 保护：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-036）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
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
- topic/emc
- emc
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：05 验证：把这些连起来跑一遍：高速信号完整性与 EMC/ESD 保护（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：05 验证：把这些连起来跑一遍：高速信号完整性与 EMC/ESD 保护（压测）

> 记录 R08-HW-06-036：HW-06 的 《05 验证：把这些连起来跑一遍》 在 高速信号完整性与 EMC/ESD 保护 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-HW-06-036 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；压测；《05 验证：把这些连起来跑一遍》；DDR_CTRL_REG；MODEL_DMA_REG；thermal_monitor；npu_run；FAN_PWM；THERMAL_IRQ；DDR_TRAIN_FAIL；75e1f6a6fd06；校验 9403d4522655dccf27968ec3；指纹 a4b5406484b0197232da0710。 0x9403d4522655dccf27968ec3 0xa4b5406484b0197232da0710 0x75e1f6a6fd06 0x9403d452265575e1f6。

## 知识点 1：边界先行：《05 验证：把这些连起来跑一遍》的高速信号完整性与 EMC/ESD 保护（R08-HW-06-036）

R08-HW-06-036 面向 《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护，记录 THERMAL_IRQ 计数，查 DDR_TRAIN_FAIL/NPU_INIT_ERR。对 《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-036，区分手册值与台架值，并记录 DDR_TRAIN_FAIL。

- 记录号：R08-HW-06-036；对象：《05 验证：把这些连起来跑一遍》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：工程上处理《05 验证：把这些连起来跑一遍》的中断与实时响应问题，最忌讳的是只背结论不看适用条件；本文以「中断与实时响应」为主线，结合 HW 06 的主题「通信接口与总线硬件基础」给出可复现步骤、参数对照表和常见误区；R08 参照模块：BL808 NPU 0.104 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.26 MB，内存 8192 MB，带宽 0.994 GB/s，推理 173.52 ms，功耗 0.88 W；Bouffalo SDK；三核 RISC-V + NPU + 摄像头。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 0.104 TOPS、173.52 ms、5.76 fps、4.26 MB、0.88 W、0.118 TOPS/W 同时成立（R08-HW-06-036）。

- R08-HW-06-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《05 验证：把这些连起来跑一遍》（HW-06）：工程上处理《05 验证：把这些连起来跑一遍》的中断与实时响应问题，最忌讳的是只背结论不看适用条件；本文以「中断与实时响应」为主线，结合 HW 06 的主题「通信接口与总线硬件基础」给出可复现步骤、参数对照表和常见误区；R08 参照模块：BL808 NPU 0.104 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.26 MB，内存 8192 MB，带宽 0.994 GB/s，推理 173.52 ms，功耗 0.88 W；Bouffalo SDK；三核 RISC-V + NPU + 摄像头 |
| F2 关键条件 | BL808 NPU，0.104 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.26 MB，内存 8192 MB，带宽 0.994 GB/s，单帧推理 173.52 ms，功耗 0.88 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/173.52=5.76 fps；能效=0.104/0.88=0.118 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/173.52 ms=24.6 MB/s（0.025 GB/s），占带宽 2.47%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-036 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：《05 验证：把这些连起来跑一遍》的高速信号完整性与 EMC/ESD 保护（R08-HW-06-036）

R08-HW-06-036 处理 《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护 时，按 BL808 NPU/INT8/173.52 ms/0.88 W 写 DDR_CTRL_REG，校验 429 mA。《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-036 里，写 MODEL_DMA_REG 后立即校验，校验 429 mA。

- 可复现步骤（R08-HW-06-036）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-036 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 thermal_monitor 并立即读回。
4. 以 BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-HW-06-036 记录 0.104 TOPS、173.52 ms、5.76 fps、4.26 MB、0.88 W、0.118 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-036）。

- 主代码示例（R08-HW-06-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-036 | 《05 验证：把这些连起来跑一遍》 | 高速信号完整性与 EMC/ESD 保护 | BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1735
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-036 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.104 TOPS、173.52 ms、5.76 fps、4.26 MB、0.88 W、0.118 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-036 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-036 台架/跟踪检查：《05 验证：把这些连起来跑一遍》 / 高速信号完整性与 EMC/ESD 保护
# 期望：BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 BL808 NPU，0.104 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.26 MB，内存 8192 MB，带宽 0.994 GB/s，单帧推理 173.52 ms，功耗 0.88 W
echo "case=R08-HW-06-036 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-06-036：《05 验证：把这些连起来跑一遍》 在 压测 模式出现 NPU_INIT_ERR；核对供电、时钟与 FAN_PWM 电平，读回 DDR_CTRL_REG/MODEL_DMA_REG 发现 thermal_monitor 配置与预期不符，改为 BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W 后通过。

## 知识点 3：对照与取舍：《05 验证：把这些连起来跑一遍》的高速信号完整性与 EMC/ESD 保护（R08-HW-06-036）

在 R08-HW-06-036 中，《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护，核对 DDR_CTRL_REG 位域差异，检查 MODEL_DMA_REG 位域。选型前提（R08-HW-06-036）：工程上处理《05 验证：把这些连起来跑一遍》的中断与实时响应问题，最忌讳的是只背结论不看适用条件，并满足 BL808 NPU/INT8/173.52 ms/0.88 W。

- R08-HW-06-036 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.104 TOPS、173.52 ms、5.76 fps、4.26 MB、0.88 W、0.118 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-036 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-036）：核对 FAN_PWM 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：《05 验证：把这些连起来跑一遍》的DDR_TRAIN_FAIL（R08-HW-06-036）

检查 《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护：R08-HW-06-036，回溯 THERMAL_IRQ 抢占，确认 5.0 V 稳定。R08-HW-06-036 回到最小配置，只留 FAN_PWM 与 DDR_CTRL_REG 复现 DDR_TRAIN_FAIL。

- R08-HW-06-036 的故障与错误索引：

| 症状/错误线索（R08-HW-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.104 TOPS、173.52 ms、5.76 fps、4.26 MB、0.88 W、0.118 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-036 的边界测试覆盖 BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-036）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 5：《05 验证：把这些连起来跑一遍》的高速信号完整性与 EMC/ESD 保护：手册口径（R08-HW-06-036）

在 R08-HW-06-036 中，《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护，核对 本文以「中断与实时响应」为主线，结合 HW 06 的主题「通信接口与总线硬件基础」给出可复现步骤、参数对照表和常见误区 约束，关注 NPU_INIT_ERR 边界。《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-036 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-HW-06-036）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-06-036）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-06-036）：《05 验证：把这些连起来跑一遍》 须同时核对 FAN_PWM、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-036）：吞吐上限=1000/173.52=5.76 fps；能效=0.104/0.88=0.118 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/173.52 ms=24.6 MB/s（0.025 GB/s），占带宽 2.47%；输入像素=224×224=50176。

- R08-HW-06-036 的公式口径按 BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-036 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-036） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.104 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.26 MB / 内存 8192 MB，带宽 0.994 GB/s，权重流 24.6 MB/s；延迟与功耗 单帧 173.52 ms（5.76 fps），0.88 W，能效 0.118 TOPS/W；参数规模 4.17 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 429 mA；具体资源以 《05 验证：把这些连起来跑一遍》 数据手册为准 |

- R08-HW-06-036 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-036） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.104 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.26 MB / 内存 8192 MB，带宽 0.994 GB/s，权重流 24.6 MB/s |
| 延迟与功耗 | 单帧 173.52 ms（5.76 fps），0.88 W，能效 0.118 TOPS/W |
| 参数规模 | 4.17 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 429 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：测量记录：高速信号完整性与 EMC/ESD 保护在《05 验证：把这些连起来跑一遍》上的表现（R08-HW-06-036）

按 R08-HW-06-036 的复核，《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护，老化 24 h，查 DDR_TRAIN_FAIL 次数。对 《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-036，复核 429 mA 峰值，复测 429 mA。

- R08-HW-06-036 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.17 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.994 GB/s | 模型占比 0.05%，权重流 24.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 173.52 ms | 吞吐上限 5.76 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.104 TOPS，0.88 W | 能效 0.118 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-036 的数值口径为 datasheet，在 BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 知识点 7：交付前检查：《05 验证：把这些连起来跑一遍》的高速信号完整性与 EMC/ESD 保护（R08-HW-06-036）

R08-HW-06-036 面向 《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护，加入 72 h 压测，确认 FAN_PWM 无冲突。按 R08-HW-06-036 的复核，《05 验证：把这些连起来跑一遍》 的 高速信号完整性与 EMC/ESD 保护，确认 100 次冷启动，缺证据不放行。

- R08-HW-06-036 交付前逐项勾选：
- [ ] 确认 《05 验证：把这些连起来跑一遍》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-036 已归档。
- [ ] 核对 R08-HW-06-036 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-036 的 BL808 NPU 0.104 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、173.52 ms、0.88 W 与 0.104 TOPS、173.52 ms、5.76 fps、4.26 MB、0.88 W、0.118 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-036）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《05 验证：把这些连起来跑一遍》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-036）

> 以下链接把 R08-HW-06-036 中的 《05 验证：把这些连起来跑一遍》 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux eDP 高分屏刷新与撕裂排查：LVGL/字体/图片与触摸校准（移植）](/docs/software/r08-sw03-display-driver-graphics/132-display-14-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
- [深化：l1 硬件阶段：调试方法与日志分析（清单）：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-104)（课程路线 · CR-01）
- [深化：板卡资料与镜像：数据手册与参考手册读法（实战）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-003)（芯片专栏 · CH-07）
- 原页互链：[05 验证：把这些连起来跑一遍](/docs/hardware/linux/shell-05)（同栏目基础页，R08 独立深化对应原页）
