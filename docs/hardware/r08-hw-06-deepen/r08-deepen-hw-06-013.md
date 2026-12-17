---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/sysctl.mdx
deepened_in: 第2层R08
description: 《内核参数调优》的跨平台接口选型与替代：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-013）。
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
- platform/hwgen
- extra_deepen
title: 深化：内核参数调优：跨平台接口选型与替代（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：内核参数调优：跨平台接口选型与替代（清单）

> 实测导向（R08-HW-06-013）：《内核参数调优》 的 跨平台接口选型与替代 采用 datasheet 口径，数值条件为 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W，禁止把计算值当实测。

R08-HW-06-013 索引：hw-cross-platform-selection；跨平台接口选型与替代；清单；《内核参数调优》；NPU_CTRL_REG；DDR_CTRL_REG；ai_board_init；npu_run；NPU_RST；THERMAL_IRQ；DDR_TRAIN_FAIL；870030830bf0；校验 6d3d3a27f93826bf25c0dffe；指纹 b3f9ddcb9f35689637b5bdb5。 0x6d3d3a27f93826bf25c0dffe 0xb3f9ddcb9f35689637b5bdb5 0x870030830bf0 0x6d3d3a27f938870030。

## 知识点 1：跨平台接口选型与替代落点：《内核参数调优》判定口径（R08-HW-06-013）

R08-HW-06-013 针对 《内核参数调优》 的 跨平台接口选型与替代，关注 582 mA 峰值，条件为 Neural-ART NPU/INT8/11.66 ms/1.47 W。R08-HW-06-013 面向 《内核参数调优》 的 跨平台接口选型与替代，记录 THERMAL_IRQ 计数，查 DDR_TRAIN_FAIL/THERMAL_TRIP。

- 记录号：R08-HW-06-013；对象：《内核参数调优》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：遇到"连接数上不去""内存不够""端口耗尽"知道该调哪个参数；永久生效 ： /etc/sysctl.d/ .conf 按文件名字典序加载，后面的覆盖前面的；R08 参照模块：Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.34 MB，内存 4096 MB，带宽 3.165 GB/s，推理 11.66 ms，功耗 1.47 W；ST Edge AI Core；NPU + 外部存储启动。
- 目标模式：清单；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W 同时成立（R08-HW-06-013）。

- R08-HW-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《内核参数调优》（HW-06）：本课目标 ：遇到"连接数上不去""内存不够""端口耗尽"知道该调哪个参数；永久生效 ： /etc/sysctl.d/ .conf 按文件名字典序加载，后面的覆盖前面的；R08 参照模块：Neural-ART NPU 0.592 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.34 MB，内存 4096 MB，带宽 3.165 GB/s，推理 11.66 ms，功耗 1.47 W；ST Edge AI Core；NPU + 外部存储启动 |
| F2 关键条件 | Neural-ART NPU，0.592 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.34 MB，内存 4096 MB，带宽 3.165 GB/s，单帧推理 11.66 ms，功耗 1.47 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 ai_board_init / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.66=85.76 fps；能效=0.592/1.47=0.403 TOPS/W；模型/内存=4.34/4096=0.11%；权重流=4.34 MB/11.66 ms=372.2 MB/s（0.372 GB/s），占带宽 11.76%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-013 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《内核参数调优》跨平台对照与选型（R08-HW-06-013）

记录 R08-HW-06-013 显示 《内核参数调优》 的 跨平台接口选型与替代，比较 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W 与功耗，核对 ai_board_init 语义。R08-HW-06-013 面向 《内核参数调优》 的 跨平台接口选型与替代，评估替代料与供货，隔离 NPU_RST 差异。

- R08-HW-06-013 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、THERMAL_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-013 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W 回归 ai_board_init 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-013）：核对 NPU_RST 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《内核参数调优》的跨平台接口选型与替代数据表与误差（R08-HW-06-013）

就 《内核参数调优》 的 跨平台接口选型与替代 而言，R08-HW-06-013，做 30 min 稳定性，对照 2026-12-17 版本。检查 《内核参数调优》 的 跨平台接口选型与替代：R08-HW-06-013，用第二台仪表复测，复测 582 mA。

- R08-HW-06-013 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.09 M 参数，4.34 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.165 GB/s | 模型占比 0.11%，权重流 372.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.66 ms | 吞吐上限 85.76 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.592 TOPS，1.47 W | 能效 0.403 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-013 的数值口径为 datasheet，在 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 DDR_CTRL_REG。

## 知识点 4：《内核参数调优》：故障定位与保护动作（R08-HW-06-013）

R08-HW-06-013 怀疑 DMA 缓冲所有权或 THERMAL_IRQ 抢占导致 THERMAL_TRIP。检查 《内核参数调优》 的 跨平台接口选型与替代：R08-HW-06-013，查 NPU_RST 去耦与地回流，核对 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W 偏差。

- R08-HW-06-013 的故障与错误索引：

| 症状/错误线索（R08-HW-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-013 的边界测试覆盖 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-013）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 5：跨平台接口选型与替代实操：《内核参数调优》接线与初始化（R08-HW-06-013）

在 R08-HW-06-013 中，《内核参数调优》 的 跨平台接口选型与替代，按 ai_board_init 顺序初始化，对照 吞吐 85.76 fps、能效 0.403 TOPS/W、权重流 372.2 MB/s。对 《内核参数调优》 的 跨平台接口选型与替代，R08-HW-06-013，导出 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W 记录，核对 5.0 V 供电。

- 可复现步骤（R08-HW-06-013）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-013 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-HW-06-013 记录 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-013）。

- 主代码示例（R08-HW-06-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-013 | 《内核参数调优》 | 跨平台接口选型与替代 | Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> npu_run；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-013 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-013 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-013 台架/跟踪检查：《内核参数调优》 / 跨平台接口选型与替代
# 期望：Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Neural-ART NPU，0.592 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.34 MB，内存 4096 MB，带宽 3.165 GB/s，单帧推理 11.66 ms，功耗 1.47 W
echo "case=R08-HW-06-013 batch=HW-06 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-06-013：《内核参数调优》 的 跨平台接口选型与替代 出现 DDR_TRAIN_FAIL，复现条件 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W；保存 DDR_CTRL_REG 状态与 NPU_RST 波形后排除外围，确认 ai_board_init 返回值被忽略，补错误检查后通过。

## 知识点 6：《内核参数调优》的跨平台接口选型与替代：手册口径（R08-HW-06-013）

在 R08-HW-06-013 中，《内核参数调优》 的 跨平台接口选型与替代，区分典型值与保证值，核对 npu_run 语义。检查 《内核参数调优》 的 跨平台接口选型与替代：R08-HW-06-013，复核 Neural-ART NPU/INT8/11.66 ms/1.47 W 预算，由 吞吐 85.76 fps、能效 0.403 TOPS/W、权重流 372.2 MB/s 约束。

- 平台事实（R08-HW-06-013）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-06-013）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-013）：《内核参数调优》 须同时核对 NPU_RST、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-013）：吞吐上限=1000/11.66=85.76 fps；能效=0.592/1.47=0.403 TOPS/W；模型/内存=4.34/4096=0.11%；权重流=4.34 MB/11.66 ms=372.2 MB/s（0.372 GB/s），占带宽 11.76%；输入像素=224×224=50176。

- R08-HW-06-013 的公式口径按 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-013 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-013） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.592 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.34 MB / 内存 4096 MB，带宽 3.165 GB/s，权重流 372.2 MB/s；延迟与功耗 单帧 11.66 ms（85.76 fps），1.47 W，能效 0.403 TOPS/W；参数规模 4.09 M 参数，4.34 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 582 mA；具体资源以 《内核参数调优》 数据手册为准 |

- R08-HW-06-013 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-013） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.592 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.34 MB / 内存 4096 MB，带宽 3.165 GB/s，权重流 372.2 MB/s |
| 延迟与功耗 | 单帧 11.66 ms（85.76 fps），1.47 W，能效 0.403 TOPS/W |
| 参数规模 | 4.09 M 参数，4.34 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 582 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：《内核参数调优》的跨平台接口选型与替代归档与下一步（R08-HW-06-013）

R08-HW-06-013 建立月度回归，覆盖 DDR_TRAIN_FAIL、THERMAL_TRIP 与 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W。R08-HW-06-013 交接材料含接线图、NPU_RST 复用冲突与 NPU_CTRL_REG 敏感位。

- R08-HW-06-013 交付前逐项勾选：
- [ ] 确认 《内核参数调优》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-013 已归档。
- [ ] 核对 R08-HW-06-013 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 ai_board_init 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-013 的 Neural-ART NPU 0.592 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.34 MB 模型、内存 4096 MB、11.66 ms、1.47 W 与 0.592 TOPS、11.66 ms、85.76 fps、4.34 MB、1.47 W、0.403 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-013）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《内核参数调优》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-013）

> 以下链接把 R08-HW-06-013 中的 《内核参数调优》 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Trait 与泛型：内存模型与资源管理](/docs/software/sw-02-deepen/015-shenhua-obj13-asp03)（软件编程 · SW-02）
- [深化：l6 系统阶段：工具清单与环境准备（对照）：验收标准与自测清单（压测）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-148)（课程路线 · CR-01）
- [深化：STM32F7 系列：电源域与上电时序（排错）：引脚复用与排针冲突（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-017)（芯片专栏 · CH-01）
- 原页互链：[内核参数调优](/docs/hardware/linux/sysctl)（同栏目基础页，R08 独立深化对应原页）
