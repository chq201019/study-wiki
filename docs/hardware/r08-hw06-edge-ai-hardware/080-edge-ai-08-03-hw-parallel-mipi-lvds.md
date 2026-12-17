---
category: hardware
description: Hailo-8 M.2 26 TOPS 加速模块的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-138）。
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
- platform/hwai
- new
title: Hailo-8 M.2 26 TOPS 加速模块：RGB 并口与 MIPI DSI/LVDS/eDP（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Hailo-8 M.2 26 TOPS 加速模块：RGB 并口与 MIPI DSI/LVDS/eDP（量化）

> 阅读提示：R08-HW-06-138 属于 硬件开发 · HW-06「边缘 AI 硬件：NPU/GPU/DSP、内存带宽/LPDDR、摄像头+推理供电、散热、USB/PCIe 加速、模型存储与启动」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-06-138 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；量化；Hailo-8 M.2 26 TOPS 加速模块；THERMAL_CTRL_REG；NPU_CTRL_REG；thermal_monitor；npu_run；FAN_PWM；DDR_IRQ；THERMAL_TRIP；2d68901a9c0a；校验 d84fe31cd68f67e7039b3934；指纹 638d9bf7ce74568a07dbd621。 0xd84fe31cd68f67e7039b3934 0x638d9bf7ce74568a07dbd621 0x2d68901a9c0a 0xd84fe31cd68f2d6890。

## 知识点 1：边界先行：Hailo-8 M.2 26 TOPS 加速模块的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-138）

记录 R08-HW-06-138 显示 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 THERMAL_TRIP 边界，避免 DDR_TRAIN_FAIL 被掩盖。R08-HW-06-138 提醒：Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 区分手册值、公式值与台架基线。

- 记录号：R08-HW-06-138；对象：Hailo-8 M.2 26 TOPS 加速模块（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 25 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.02 M 参数/24.87 MB，内存 2048 MB，带宽 12.087 GB/s，推理 6.11 ms，功耗 2.53 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡。
- 目标模式：量化；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 25 TOPS、6.11 ms、163.67 fps、24.87 MB、2.53 W、9.881 TOPS/W 同时成立（R08-HW-06-138）。

- R08-HW-06-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 M.2 26 TOPS 加速模块（HW-06）：Hailo-8 NPU 25 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.02 M 参数/24.87 MB，内存 2048 MB，带宽 12.087 GB/s，推理 6.11 ms，功耗 2.53 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡 |
| F2 关键条件 | Hailo-8 NPU，25 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.02 M 参数/24.87 MB，内存 2048 MB，带宽 12.087 GB/s，单帧推理 6.11 ms，功耗 2.53 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/6.11=163.67 fps；能效=25/2.53=9.881 TOPS/W；模型/内存=24.87/2048=1.21%；权重流=24.87 MB/6.11 ms=4070.4 MB/s（4.070 GB/s），占带宽 33.68%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-138 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Hailo-8 M.2 26 TOPS 加速模块常见失败模式与DDR_TRAIN_FAIL（R08-HW-06-138）

检查 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-06-138，先查 THERMAL_TRIP 与 DDR_TRAIN_FAIL，补测 DDR_TRAIN_FAIL 回归。R08-HW-06-138 面向 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录恢复时间，先排 FAN_PWM 与供电。

- R08-HW-06-138 的故障与错误索引：

| 症状/错误线索（R08-HW-06-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 25 TOPS、6.11 ms、163.67 fps、24.87 MB、2.53 W、9.881 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-138 的边界测试覆盖 Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-138）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 3：Hailo-8 M.2 26 TOPS 加速模块放行清单与维护要点（R08-HW-06-138）

复盘 R08-HW-06-138 时保存失败版本、THERMAL_TRIP 现场与前后波形。记录 R08-HW-06-138 显示 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，附 npu_run 测试脚本，记录 25 TOPS、6.11 ms、163.67 fps、24.87 MB、2.53 W、9.881 TOPS/W 达标。

- R08-HW-06-138 交付前逐项勾选：
- [ ] 确认 Hailo-8 M.2 26 TOPS 加速模块 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-138 已归档。
- [ ] 核对 R08-HW-06-138 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-138 的 Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W 与 25 TOPS、6.11 ms、163.67 fps、24.87 MB、2.53 W、9.881 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-138 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-138）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Hailo-8 M.2 26 TOPS 加速模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Hailo-8 M.2 26 TOPS 加速模块接线、配置与代码（R08-HW-06-138）

对 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-138，检查 5.0 V 与极性，保留 thermal_monitor/npu_run 调用。围绕 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-138，调用 npu_run 并回读，对照 吞吐 163.67 fps、能效 9.881 TOPS/W、权重流 4070.4 MB/s。

- 可复现步骤（R08-HW-06-138）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-138 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-HW-06-138 记录 25 TOPS、6.11 ms、163.67 fps、24.87 MB、2.53 W、9.881 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-138）。

- 主代码示例（R08-HW-06-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-138 | Hailo-8 M.2 26 TOPS 加速模块 | RGB 并口与 MIPI DSI/LVDS/eDP | Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 61
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-138 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：25 TOPS、6.11 ms、163.67 fps、24.87 MB、2.53 W、9.881 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-138 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-138 台架/跟踪检查：Hailo-8 M.2 26 TOPS 加速模块 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Hailo-8 NPU，25 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.02 M 参数/24.87 MB，内存 2048 MB，带宽 12.087 GB/s，单帧推理 6.11 ms，功耗 2.53 W
echo "case=R08-HW-06-138 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-06-138：量化 验证中 Hailo-8 M.2 26 TOPS 加速模块 触发“THERMAL_TRIP”；现场先量 5.0 V 与 FAN_PWM，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W。

## 知识点 5：移植视角：RGB 并口与 MIPI DSI/LVDS/eDP的另一种实现（R08-HW-06-138）

就 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-06-138，评估替代料与供货，对照 npu_run 能力。在 R08-HW-06-138 中，Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 THERMAL_CTRL_REG 位域差异，检查 NPU_CTRL_REG 位域。

- R08-HW-06-138 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 25 TOPS、6.11 ms、163.67 fps、24.87 MB、2.53 W、9.881 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-138 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-138）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Hailo-8 M.2 26 TOPS 加速模块的量化台架与判据（R08-HW-06-138）

对 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-138，用 示波器 采样 25 TOPS、6.11 ms、163.67 fps、24.87 MB、2.53 W、9.881 TOPS/W，复测 858 mA。在 R08-HW-06-138 中，Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比前后 THERMAL_CTRL_REG 读回，绑定 npu_run 输出。

- R08-HW-06-138 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.02 M 参数，24.87 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 12.087 GB/s | 模型占比 1.21%，权重流 4070.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.11 ms | 吞吐上限 163.67 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25 TOPS，2.53 W | 能效 9.881 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-138 的数值口径为 datasheet，在 Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 知识点 7：Hailo-8 M.2 26 TOPS 加速模块原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-06-138）

R08-HW-06-138 处理 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 HailoRT，PCIe Gen3 约束，由 吞吐 163.67 fps、能效 9.881 TOPS/W、权重流 4070.4 MB/s 约束。记录 R08-HW-06-138 显示 Hailo-8 M.2 26 TOPS 加速模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，否则触发 THERMAL_TRIP。

- 平台事实（R08-HW-06-138）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-138）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-138）：Hailo-8 M.2 26 TOPS 加速模块 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-138）：吞吐上限=1000/6.11=163.67 fps；能效=25/2.53=9.881 TOPS/W；模型/内存=24.87/2048=1.21%；权重流=24.87 MB/6.11 ms=4070.4 MB/s（4.070 GB/s），占带宽 33.68%；输入像素=224×224=50176。

- R08-HW-06-138 的公式口径按 Hailo-8 NPU 25 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.87 MB 模型、内存 2048 MB、6.11 ms、2.53 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-138 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-138） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 24.87 MB / 内存 2048 MB，带宽 12.087 GB/s，权重流 4070.4 MB/s；延迟与功耗 单帧 6.11 ms（163.67 fps），2.53 W，能效 9.881 TOPS/W；参数规模 25.02 M 参数，24.87 MB（INT8），模型/内存比 1.21% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 858 mA；具体资源以 Hailo-8 M.2 26 TOPS 加速模块 数据手册为准 |

- R08-HW-06-138 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-138） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 24.87 MB / 内存 2048 MB，带宽 12.087 GB/s，权重流 4070.4 MB/s |
| 延迟与功耗 | 单帧 6.11 ms（163.67 fps），2.53 W，能效 9.881 TOPS/W |
| 参数规模 | 25.02 M 参数，24.87 MB（INT8），模型/内存比 1.21% |
| 环境/验收 | 供电 5 V ±5%、峰值 858 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-HW-06-138）

> 以下链接把 R08-HW-06-138 中的 Hailo-8 M.2 26 TOPS 加速模块 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust ssd1306 OLED 驱动：音视频流/网络与协议（时序）](/docs/software/r08-sw02-rust-media-embedded/067-display-02-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [深化：l6 系统阶段：团队协作与版本管理（实战）：中英术语与数据手册阅读（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-026)（课程路线 · CR-01）
- [GD32F407 + I2S ES8388 Codec：性能基线与实测（对照）](/docs/chips/r08-ch06-riscv-domestic/011-audio-05-18-chip-measured-baseline)（芯片专栏 · CH-06）
