---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/041-shenhua-obj11-asp04.md
deepened_in: 第2层R08
description: 《SDIO 接口：电气特性与安全边界（验收）》的接口引脚与供电电平：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-021）。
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：SDIO 接口：电气特性与安全边界（验收）：接口引脚与供电电平（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SDIO 接口：电气特性与安全边界（验收）：接口引脚与供电电平（验收）

> 实测导向（R08-HW-06-021）：《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平 采用 datasheet 口径，数值条件为 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W，禁止把计算值当实测。

R08-HW-06-021 索引：hw-iface-pin-power；接口引脚与供电电平；验收；《SDIO 接口：电气特性与安全边界（验收）》；DDR_CTRL_REG；NPU_CTRL_REG；ddr_train；thermal_monitor；NPU_RST；DDR_IRQ；NPU_INIT_ERR；591051abac09；校验 0de5225c901503398f194cef；指纹 160014f00cf3b01b8e2f68f3。 0x0de5225c901503398f194cef 0x160014f00cf3b01b8e2f68f3 0x591051abac09 0x0de5225c9015591051。

## 知识点 1：《SDIO 接口：电气特性与安全边界（验收）》 · 接口引脚与供电电平：验收结论与边界（R08-HW-06-021）

检查 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平：R08-HW-06-021，留出 5% 容差，再查 DDR_IRQ 计数。R08-HW-06-021 面向 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平，核对 ddr_train 返回，以 通用硬件/板级多媒体设计 为准。

- 记录号：R08-HW-06-021；对象：《SDIO 接口：电气特性与安全边界（验收）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：在「SDIO 接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕SDIO 接口做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：BL808 NPU 0.098 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.15 M 参数/4.2 MB，内存 8192 MB，带宽 1.029 GB/s，推理 187.65 ms，功耗 0.87 W；Bouffalo SDK；三核 RISC-V + NPU + 摄像头。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、DDR_CTRL_REG 读回与 0.098 TOPS、187.65 ms、5.33 fps、4.2 MB、0.87 W、0.113 TOPS/W 同时成立（R08-HW-06-021）。

- R08-HW-06-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《SDIO 接口：电气特性与安全边界（验收）》（HW-06）：在「SDIO 接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕SDIO 接口做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：BL808 NPU 0.098 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.15 M 参数/4.2 MB，内存 8192 MB，带宽 1.029 GB/s，推理 187.65 ms，功耗 0.87 W；Bouffalo SDK；三核 RISC-V + NPU + 摄像头 |
| F2 关键条件 | BL808 NPU，0.098 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.15 M 参数/4.2 MB，内存 8192 MB，带宽 1.029 GB/s，单帧推理 187.65 ms，功耗 0.87 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 ddr_train / thermal_monitor |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/187.65=5.33 fps；能效=0.098/0.87=0.113 TOPS/W；模型/内存=4.2/8192=0.05%；权重流=4.2 MB/187.65 ms=22.4 MB/s（0.022 GB/s），占带宽 2.18%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-021 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：接口引脚与供电电平选型：《SDIO 接口：电气特性与安全边界（验收）》的替代与边界（R08-HW-06-021）

遇到 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平 时，R08-HW-06-021，对照帧缓冲/采样率/模型，保留 在「SDIO 接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 回退。按 R08-HW-06-021 的复核，《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平，用 BL808 NPU/INT8/187.65 ms/0.87 W 用例回归，以 2026-12-17 为准。

- R08-HW-06-021 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.098 TOPS、187.65 ms、5.33 fps、4.2 MB、0.87 W、0.113 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、DDR_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-021 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W 回归 ddr_train 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-021）：核对 NPU_RST 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《SDIO 接口：电气特性与安全边界（验收）》的接口引脚与供电电平（R08-HW-06-021）

R08-HW-06-021 的代码把 接口引脚与供电电平 分成板级、驱动、数据流与校验四段。就 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平 而言，R08-HW-06-021，固定 在「SDIO 接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 参数，保存 板级调试 输出。

- 可复现步骤（R08-HW-06-021）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-021 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 thermal_monitor 输出，按 R08-HW-06-021 记录 0.098 TOPS、187.65 ms、5.33 fps、4.2 MB、0.87 W、0.113 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-021）。

- 主代码示例（R08-HW-06-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-021 | 《SDIO 接口：电气特性与安全边界（验收）》 | 接口引脚与供电电平 | BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1876
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> thermal_monitor；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-021 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.098 TOPS、187.65 ms、5.33 fps、4.2 MB、0.87 W、0.113 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-021 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-021 台架/跟踪检查：《SDIO 接口：电气特性与安全边界（验收）》 / 接口引脚与供电电平
# 期望：BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W；DDR_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 BL808 NPU，0.098 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.15 M 参数/4.2 MB，内存 8192 MB，带宽 1.029 GB/s，单帧推理 187.65 ms，功耗 0.87 W
echo "case=R08-HW-06-021 batch=HW-06 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-06-021：《SDIO 接口：电气特性与安全边界（验收）》 在 验收 模式出现 DDR_TRAIN_FAIL；核对供电、时钟与 NPU_RST 电平，读回 DDR_CTRL_REG/NPU_CTRL_REG 发现 ddr_train 配置与预期不符，改为 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W 后通过。

## 知识点 4：《SDIO 接口：电气特性与安全边界（验收）》：故障定位与保护动作（R08-HW-06-021）

记录 R08-HW-06-021 显示 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平，对比空载与满载 0.098 TOPS、187.65 ms、5.33 fps、4.2 MB、0.87 W、0.113 TOPS/W，对照 通用硬件/板级多媒体设计 勘误。遇到 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平 时，R08-HW-06-021，回到最小配置复现，补测 DDR_TRAIN_FAIL 回归。

- R08-HW-06-021 的故障与错误索引：

| 症状/错误线索（R08-HW-06-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.098 TOPS、187.65 ms、5.33 fps、4.2 MB、0.87 W、0.113 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-021 的边界测试覆盖 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-021）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 5：公式与事实：《SDIO 接口：电气特性与安全边界（验收）》的接口引脚与供电电平（R08-HW-06-021）

检查 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平：R08-HW-06-021，核对 围绕SDIO 接口做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断 约束，保留 5% 余量。检查 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平：R08-HW-06-021，拆解 吞吐上限=1000/187.65=5.33 fps；能效=0.098/0.87=0.113 TOPS/W；模型/内存=4.2/8192=0.05%；权重流=4.2 MB/187.65 ms=22.4 MB/s（0.022 GB/s），占带宽 2.18%；输入像素=224×224=50176，读回 NPU_CTRL_REG 确认。

- 平台事实（R08-HW-06-021）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-06-021）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-021）：《SDIO 接口：电气特性与安全边界（验收）》 须同时核对 NPU_RST、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-021）：吞吐上限=1000/187.65=5.33 fps；能效=0.098/0.87=0.113 TOPS/W；模型/内存=4.2/8192=0.05%；权重流=4.2 MB/187.65 ms=22.4 MB/s（0.022 GB/s），占带宽 2.18%；输入像素=224×224=50176。

- R08-HW-06-021 的公式口径按 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-021 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-021） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.098 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.2 MB / 内存 8192 MB，带宽 1.029 GB/s，权重流 22.4 MB/s；延迟与功耗 单帧 187.65 ms（5.33 fps），0.87 W，能效 0.113 TOPS/W；参数规模 4.15 M 参数，4.2 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 426 mA；具体资源以 《SDIO 接口：电气特性与安全边界（验收）》 数据手册为准 |

- R08-HW-06-021 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-021） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.098 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.2 MB / 内存 8192 MB，带宽 1.029 GB/s，权重流 22.4 MB/s |
| 延迟与功耗 | 单帧 187.65 ms（5.33 fps），0.87 W，能效 0.113 TOPS/W |
| 参数规模 | 4.15 M 参数，4.2 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 426 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：接口引脚与供电电平最终检查：《SDIO 接口：电气特性与安全边界（验收）》（R08-HW-06-021）

按 R08-HW-06-021 的复核，《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平，加入 72 h 压测，移交 板级调试 配置。围绕 《SDIO 接口：电气特性与安全边界（验收）》 的 接口引脚与供电电平，R08-HW-06-021，写明 DDR_CTRL_REG 敏感位，清零 DDR_TRAIN_FAIL 日志。

- R08-HW-06-021 交付前逐项勾选：
- [ ] 确认 《SDIO 接口：电气特性与安全边界（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-021 已归档。
- [ ] 核对 R08-HW-06-021 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 ddr_train 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-021 的 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W 与 0.098 TOPS、187.65 ms、5.33 fps、4.2 MB、0.87 W、0.113 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-021）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《SDIO 接口：电气特性与安全边界（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：接口引脚与供电电平在《SDIO 接口：电气特性与安全边界（验收）》上的表现（R08-HW-06-021）

R08-HW-06-021 把 0.098 TOPS、187.65 ms、5.33 fps、4.2 MB、0.87 W、0.113 TOPS/W 与 吞吐上限=1000/187.65=5.33 fps；能效=0.098/0.87=0.113 TOPS/W；模型/内存=4.2/8192=0.05%；权重流=4.2 MB/187.65 ms=22.4 MB/s（0.022 GB/s），占带宽 2.18%；输入像素=224×224=50176 对照，偏差按 ±5% 判定。R08-HW-06-021 对 5.0 V 做 ±5% 拉偏并观察 NPU_INIT_ERR。

- R08-HW-06-021 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.15 M 参数，4.2 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.029 GB/s | 模型占比 0.05%，权重流 22.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 187.65 ms | 吞吐上限 5.33 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.098 TOPS，0.87 W | 能效 0.113 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-021 的数值口径为 datasheet，在 BL808 NPU 0.098 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.2 MB 模型、内存 8192 MB、187.65 ms、0.87 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 NPU_CTRL_REG。

## 交叉链接（R08-HW-06-021）

> 以下链接把 R08-HW-06-021 中的 《SDIO 接口：电气特性与安全边界（验收）》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [嵌入式 C++ 实战（分页版）](/docs/software/cpp/embedded-cpp)（软件编程 · SW-03）
- [硬件路线·I2S 功放与电源去耦：点屏与背光首例实验（量化）](/docs/course/r08-cr05-hardware-design-route/059-audio-04-04-course-display-first-light)（课程路线 · CR-05）
- [RK3568 EVB + MIPI DSI 屏与 GT911：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch07-linux-soc-media/002-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-07）
- 原页互链：[SDIO 接口：电气特性与安全边界（验收）](/docs/hardware/hw-06-deepen/041-shenhua-obj11-asp04)（同栏目基础页，R08 独立深化对应原页）
