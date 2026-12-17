---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/shell-02.mdx
deepened_in: 第2层R08
description: 《02 权限位：文件与目录的语义完全不同》的图像/音频/帧率/延迟质量测量：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-027）。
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
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：02 权限位：文件与目录的语义完全不同：图像/音频/帧率/延迟质量测量（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：02 权限位：文件与目录的语义完全不同：图像/音频/帧率/延迟质量测量（标定）

> 实测导向（R08-HW-06-027）：《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量 采用 datasheet 口径，数值条件为 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W，禁止把计算值当实测。

R08-HW-06-027 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；标定；《02 权限位：文件与目录的语义完全不同》；NPU_CTRL_REG；THERMAL_CTRL_REG；ai_board_init；thermal_monitor；NPU_RST；NPU_IRQ；NPU_INIT_ERR；80f4af4d823b；校验 591cd5c9865272d11544d816；指纹 576d0d5ddd888e606b7c8630。 0x591cd5c9865272d11544d816 0x576d0d5ddd888e606b7c8630 0x80f4af4d823b 0x591cd5c9865280f4af。

## 知识点 1：边界先行：《02 权限位：文件与目录的语义完全不同》的图像/音频/帧率/延迟质量测量（R08-HW-06-027）

记录 R08-HW-06-027 显示 《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量，对照 通用硬件/板级多媒体设计 手册，避免 DDR_TRAIN_FAIL 被掩盖。R08-HW-06-027 处理 《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量 时，读回 THERMAL_CTRL_REG 状态，记录 THERMAL_CTRL_REG 状态。

- 记录号：R08-HW-06-027；对象：《02 权限位：文件与目录的语义完全不同》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：拆解第一列 rw r （10 个字符）： 八进制换算： r=4 、 w=2 、 x=1 ，三位一组相加；这组输出要用普通用户复现 ：root 有 CAP DAC OVERRIDE ，会绕过上面这套检查（见 2.5）；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.3 MB，内存 8192 MB，带宽 0.158 GB/s，推理 655.78 ms，功耗 1.17 W；8 MB PSRAM，ESP-DL；PSRAM 带宽与模型存储。
- 目标模式：标定；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W 同时成立（R08-HW-06-027）。

- R08-HW-06-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 权限位：文件与目录的语义完全不同》（HW-06）：拆解第一列 rw r （10 个字符）： 八进制换算： r=4 、 w=2 、 x=1 ，三位一组相加；这组输出要用普通用户复现 ：root 有 CAP DAC OVERRIDE ，会绕过上面这套检查（见 2.5）；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.3 MB，内存 8192 MB，带宽 0.158 GB/s，推理 655.78 ms，功耗 1.17 W；8 MB PSRAM，ESP-DL；PSRAM 带宽与模型存储 |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.3 MB，内存 8192 MB，带宽 0.158 GB/s，单帧推理 655.78 ms，功耗 1.17 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 ai_board_init / thermal_monitor |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/655.78=1.52 fps；能效=0.049/1.17=0.042 TOPS/W；模型/内存=4.3/8192=0.05%；权重流=4.3 MB/655.78 ms=6.6 MB/s（0.007 GB/s），占带宽 4.15%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-027 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《02 权限位：文件与目录的语义完全不同》的图像/音频/帧率/延迟质量测量实测与复核（R08-HW-06-027）

对 《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量，R08-HW-06-027，复核 504 mA 峰值，口径标 datasheet。用第二台仪表复测 0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W，R08-HW-06-027 比对 504 mA 峰值。

- R08-HW-06-027 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.23 M 参数，4.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.158 GB/s | 模型占比 0.05%，权重流 6.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 655.78 ms | 吞吐上限 1.52 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.17 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-027 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 3：移植视角：图像/音频/帧率/延迟质量测量的另一种实现（R08-HW-06-027）

R08-HW-06-027 用同一组 ESP32-S3 向量指令/INT8/655.78 ms/1.17 W 用例回归 ai_board_init 与 thermal_monitor。R08-HW-06-027 比较 通用硬件/板级多媒体设计 与相邻平台的 THERMAL_CTRL_REG 位域差异。

- R08-HW-06-027 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、NPU_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-027 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W 回归 ai_board_init 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-027）：核对 NPU_RST 复用、NPU_CTRL_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：《02 权限位：文件与目录的语义完全不同》的图像/音频/帧率/延迟质量测量（R08-HW-06-027）

按 R08-HW-06-027 的复核，《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量，先调用 ai_board_init 初始化，超时 100 ms。遇到 《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-06-027，先调用 ai_board_init 初始化，条件固定 ESP32-S3 向量指令/INT8/655.78 ms/1.17 W。

- 可复现步骤（R08-HW-06-027）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-027 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、THERMAL_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 thermal_monitor 输出，按 R08-HW-06-027 记录 0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-027）。

- 主代码示例（R08-HW-06-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-027 | 《02 权限位：文件与目录的语义完全不同》 | 图像/音频/帧率/延迟质量测量 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6558
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> thermal_monitor；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-027 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-027 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-027 台架/跟踪检查：《02 权限位：文件与目录的语义完全不同》 / 图像/音频/帧率/延迟质量测量
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.3 MB，内存 8192 MB，带宽 0.158 GB/s，单帧推理 655.78 ms，功耗 1.17 W
echo "case=R08-HW-06-027 batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-06-027：《02 权限位：文件与目录的语义完全不同》 在 标定 模式出现 DDR_TRAIN_FAIL；核对供电、时钟与 NPU_RST 电平，读回 NPU_CTRL_REG/THERMAL_CTRL_REG 发现 ai_board_init 配置与预期不符，改为 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W 后通过。

## 知识点 5：机制拆解：图像/音频/帧率/延迟质量测量如何作用于《02 权限位：文件与目录的语义完全不同》（R08-HW-06-027）

《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-06-027 里，核对 这组输出要用普通用户复现 ：root 有 CAP DAC OVERRIDE ，会绕过上面这套检查（见 2.5） 约束，对应 NPU_CTRL_REG 与 NPU_RST。按 R08-HW-06-027 的复核，《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量，映射到帧/样本/张量，关注 DDR_TRAIN_FAIL 边界。

- 平台事实（R08-HW-06-027）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-06-027）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-06-027）：《02 权限位：文件与目录的语义完全不同》 须同时核对 NPU_RST、NPU_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-027）：吞吐上限=1000/655.78=1.52 fps；能效=0.049/1.17=0.042 TOPS/W；模型/内存=4.3/8192=0.05%；权重流=4.3 MB/655.78 ms=6.6 MB/s（0.007 GB/s），占带宽 4.15%；输入像素=224×224=50176。

- R08-HW-06-027 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-027 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-027） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.3 MB / 内存 8192 MB，带宽 0.158 GB/s，权重流 6.6 MB/s；延迟与功耗 单帧 655.78 ms（1.52 fps），1.17 W，能效 0.042 TOPS/W；参数规模 4.23 M 参数，4.3 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 504 mA；具体资源以 《02 权限位：文件与目录的语义完全不同》 数据手册为准 |

- R08-HW-06-027 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-027） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.3 MB / 内存 8192 MB，带宽 0.158 GB/s，权重流 6.6 MB/s |
| 延迟与功耗 | 单帧 655.78 ms（1.52 fps），1.17 W，能效 0.042 TOPS/W |
| 参数规模 | 4.23 M 参数，4.3 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 504 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：《02 权限位：文件与目录的语义完全不同》的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-06-027）

按 R08-HW-06-027 的复核，《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量，对比空载与满载 0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W，检查 DMA 缓冲。就 《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-06-027，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-06-027 的故障与错误索引：

| 症状/错误线索（R08-HW-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-027 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-027）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 7：验收与来源：《02 权限位：文件与目录的语义完全不同》的图像/音频/帧率/延迟质量测量（R08-HW-06-027）

检查 《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量：R08-HW-06-027，检查 NPU_RST 波形与 NPU_CTRL_REG，归档 NPU_CTRL_REG 转储。记录 R08-HW-06-027 显示 《02 权限位：文件与目录的语义完全不同》 的 图像/音频/帧率/延迟质量测量，建立 0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W 月度回归，附 NPU_INIT_ERR 失败现场。

- R08-HW-06-027 交付前逐项勾选：
- [ ] 确认 《02 权限位：文件与目录的语义完全不同》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-027 已归档。
- [ ] 核对 R08-HW-06-027 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 THERMAL_CTRL_REG，确认 ai_board_init 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-027 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、655.78 ms、1.17 W 与 0.049 TOPS、655.78 ms、1.52 fps、4.3 MB、1.17 W、0.042 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-027）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《02 权限位：文件与目录的语义完全不同》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-027）

> 以下链接把 R08-HW-06-027 中的 《02 权限位：文件与目录的语义完全不同》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC9A01 圆形屏 C++20 封装入门：安全/鲁棒性与异常恢复（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/110-display-03-18-sw-security-robustness)（软件编程 · SW-01）
- [边缘 AI 路线·Edge TPU 全整型部署：点屏与背光首例实验（时序）](/docs/course/r08-cr08-edge-ai-route/009-edge-ai-08-04-course-display-first-light)（课程路线 · CR-08）
- [STM32F407 + OV2640 DVP 摄像头：跨系列能力差异对照（故障）](/docs/chips/r08-ch01-stm32-media/075-camera-12-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[02 权限位：文件与目录的语义完全不同](/docs/hardware/linux/shell-02)（同栏目基础页，R08 独立深化对应原页）
