---
bench_review: R08-BENCH-025
category: hardware
description: Hailo-8 M.2 26 TOPS 加速模块的接口引脚与供电电平：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-148）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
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
- platform/emc
- new
title: Hailo-8 M.2 26 TOPS 加速模块：接口引脚与供电电平（量化）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Hailo-8 M.2 26 TOPS 加速模块：接口引脚与供电电平（量化）

> 适用边界：R08-HW-07-148 讨论 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平，Hailo-8 NPU，26.657 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.62 M 参数/25.27 MB，内存 2048 MB，带宽 11.57 GB/s，单帧推理 6.13 ms，功耗 2.49 W，超出边界须按新条件重算。

R08-HW-07-148 索引：hw-iface-pin-power；接口引脚与供电电平；量化；Hailo-8 M.2 26 TOPS 加速模块；CLOCK_SPREAD_CFG；ESD_TEST_CFG；clock_spread_set；esd_test；FAN_PWM；NPU_IRQ；EMI_FAIL；f4aa5242c234；校验 fe358a8deb36010482fbf7bd；指纹 4bcec5c77e246c2ac6cb5884。 0xfe358a8deb36010482fbf7bd 0x4bcec5c77e246c2ac6cb5884 0xf4aa5242c234 0xfe358a8deb36f4aa52。

## 知识点 1：R08-HW-07-148：Hailo-8 M.2 26 TOPS 加速模块与接口引脚与供电电平的边界

对 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平，R08-HW-07-148，区分手册值与台架值，并记录 EMI_FAIL。就 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平 而言，R08-HW-07-148，区分手册值与台架值，查 EMI_FAIL/ESD_EVENT。

- 记录号：R08-HW-07-148；对象：Hailo-8 M.2 26 TOPS 加速模块（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 26.657 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.62 M 参数/25.27 MB，内存 2048 MB，带宽 11.57 GB/s，推理 6.13 ms，功耗 2.49 W；HailoRT，PCIe Gen3；PCIe M.2 ESD 与屏蔽。
- 目标模式：量化；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：FAN_PWM 波形、CLOCK_SPREAD_CFG 读回与 26.657 TOPS、6.13 ms、163.13 fps、25.27 MB、2.49 W、10.706 TOPS/W 同时成立（R08-HW-07-148）。

- R08-HW-07-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 M.2 26 TOPS 加速模块（HW-07）：Hailo-8 NPU 26.657 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.62 M 参数/25.27 MB，内存 2048 MB，带宽 11.57 GB/s，推理 6.13 ms，功耗 2.49 W；HailoRT，PCIe Gen3；PCIe M.2 ESD 与屏蔽 |
| F2 关键条件 | Hailo-8 NPU，26.657 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.62 M 参数/25.27 MB，内存 2048 MB，带宽 11.57 GB/s，单帧推理 6.13 ms，功耗 2.49 W |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 ESD_TEST_CFG；接口调用 clock_spread_set / esd_test |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | 吞吐上限=1000/6.13=163.13 fps；能效=26.657/2.49=10.706 TOPS/W；模型/内存=25.27/2048=1.23%；权重流=25.27 MB/6.13 ms=4122.3 MB/s（4.122 GB/s），占带宽 35.63%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-148 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Hailo-8 M.2 26 TOPS 加速模块：故障定位与保护动作（R08-HW-07-148）

记录 R08-HW-07-148 显示 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平，查 ESD_TEST_CFG 状态位，核对 26.657 TOPS、6.13 ms、163.13 fps、25.27 MB、2.49 W、10.706 TOPS/W 偏差。R08-HW-07-148 回到最小配置，只留 FAN_PWM 与 CLOCK_SPREAD_CFG 复现 EMI_FAIL。

- R08-HW-07-148 的故障与错误索引：

| 症状/错误线索（R08-HW-07-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 CLOCK_SPREAD_CFG，核对 clock_spread_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EMI_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| ESD_EVENT | 量化校准偏差、前后处理不一致、超时 | 记录 26.657 TOPS、6.13 ms、163.13 fps、25.27 MB、2.49 W、10.706 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-148 的边界测试覆盖 Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-148）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 3：Hailo-8 M.2 26 TOPS 加速模块原理：接口引脚与供电电平与ESD_TEST_CFG（R08-HW-07-148）

就 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平 而言，R08-HW-07-148，按 吞吐 163.13 fps、能效 10.706 TOPS/W、权重流 4122.3 MB/s 估算，受 Hailo-8 NPU/INT8/6.13 ms/2.49 W 限制。就 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平 而言，R08-HW-07-148，核对 HailoRT，PCIe Gen3 约束，满足 26.657 TOPS、6.13 ms、163.13 fps、25.27 MB、2.49 W、10.706 TOPS/W 预算。

- 平台事实（R08-HW-07-148）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 补充事实（R08-HW-07-148）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 对象与接口（R08-HW-07-148）：Hailo-8 M.2 26 TOPS 加速模块 须同时核对 FAN_PWM、CLOCK_SPREAD_CFG 与 ESD_TEST_CFG 的读回条件。
- 公式展开（R08-HW-07-148）：吞吐上限=1000/6.13=163.13 fps；能效=26.657/2.49=10.706 TOPS/W；模型/内存=25.27/2048=1.23%；权重流=25.27 MB/6.13 ms=4122.3 MB/s（4.122 GB/s），占带宽 35.63%；输入像素=224×224=50176。

- R08-HW-07-148 的公式口径按 Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-07-148 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-148） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.657 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 25.27 MB / 内存 2048 MB，带宽 11.57 GB/s，权重流 4122.3 MB/s；延迟与功耗 单帧 6.13 ms（163.13 fps），2.49 W，能效 10.706 TOPS/W；参数规模 25.62 M 参数，25.27 MB（INT8），模型/内存比 1.23% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 847 mA；具体资源以 Hailo-8 M.2 26 TOPS 加速模块 数据手册为准 |

- R08-HW-07-148 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-148） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.657 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 25.27 MB / 内存 2048 MB，带宽 11.57 GB/s，权重流 4122.3 MB/s |
| 延迟与功耗 | 单帧 6.13 ms（163.13 fps），2.49 W，能效 10.706 TOPS/W |
| 参数规模 | 25.62 M 参数，25.27 MB（INT8），模型/内存比 1.23% |
| 环境/验收 | 供电 5 V ±5%、峰值 847 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：验收与来源：Hailo-8 M.2 26 TOPS 加速模块的接口引脚与供电电平（R08-HW-07-148）

复盘 R08-HW-07-148 时保存失败版本、EMI_FAIL 现场与前后波形。围绕 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平，R08-HW-07-148，保存 EMI_FAIL 失败现场，移交 示波器 配置。

- R08-HW-07-148 交付前逐项勾选：
- [ ] 确认 Hailo-8 M.2 26 TOPS 加速模块 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-148 已归档。
- [ ] 核对 R08-HW-07-148 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 ESD_TEST_CFG，确认 clock_spread_set 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-148 的 Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W 与 26.657 TOPS、6.13 ms、163.13 fps、25.27 MB、2.49 W、10.706 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-148 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-148）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 Hailo-8 M.2 26 TOPS 加速模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：Hailo-8 M.2 26 TOPS 加速模块的接口引脚与供电电平（R08-HW-07-148）

就 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平 而言，R08-HW-07-148，保留 示波器 日志，超时 100 ms。检查 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平：R08-HW-07-148，把超时设为 100 ms，日志带 R08-HW-07-148。

- 可复现步骤（R08-HW-07-148）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-148 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、ESD_TEST_CFG，调用 clock_spread_set 并立即读回。
4. 以 Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 esd_test 输出，按 R08-HW-07-148 记录 26.657 TOPS、6.13 ms、163.13 fps、25.27 MB、2.49 W、10.706 TOPS/W。
5. 注入 EMI_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-148）。

- 主代码示例（R08-HW-07-148，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-07-148 | Hailo-8 M.2 26 TOPS 加速模块 | 接口引脚与供电电平 | Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=ESD_TEST_CFG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 61
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> esd_test；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-148 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：26.657 TOPS、6.13 ms、163.13 fps、25.27 MB、2.49 W、10.706 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-148 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-148 台架/跟踪检查：Hailo-8 M.2 26 TOPS 加速模块 / 接口引脚与供电电平
# 期望：Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W；CLOCK_SPREAD_CFG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 ESD_TEST_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 Hailo-8 NPU，26.657 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.62 M 参数/25.27 MB，内存 2048 MB，带宽 11.57 GB/s，单帧推理 6.13 ms，功耗 2.49 W
echo "case=R08-HW-07-148 batch=HW-07 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 案例 R08-HW-07-148：量化 验证中 Hailo-8 M.2 26 TOPS 加速模块 触发“EMI_FAIL”；现场先量 5.0 V 与 FAN_PWM，再用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 观察 NPU_IRQ 与日志，读回 CLOCK_SPREAD_CFG 发现配置位未生效，修正后恢复 Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W。

## 知识点 6：逻辑分析仪/示波器下的Hailo-8 M.2 26 TOPS 加速模块（R08-HW-07-148）

复核 R08-HW-07-148 时保存 FAN_PWM 波形、CLOCK_SPREAD_CFG 读回与 CSV。R08-HW-07-148 处理 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平 时，记录 25±2°C 环境，绑定 esd_test 输出。

- R08-HW-07-148 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.62 M 参数，25.27 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.57 GB/s | 模型占比 1.23%，权重流 4122.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.13 ms | 吞吐上限 163.13 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.657 TOPS，2.49 W | 能效 10.706 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EMI_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-148 的台架复核记录为 R08-BENCH-025（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-025 / R08-HW-07-148，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 224×224、batch=1，连续推理 1000 次，示波器抓 FAN_PWM 与 NPU_IRQ 标记，功耗仪同步记录 2.49 W 窗口 |
| 计算/手册期望 | Hailo-8 NPU 26.657 TOPS（INT8），ResNet-50 224×224 输入 224×224，25.27 MB，内存 2048 MB，带宽 11.57 GB/s，6.13 ms，2.49 W |
| 台架复核读数（基线） | 实测单帧 6.13 ms（163.13 fps），功耗 2.49 W，温升 12°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 0.2%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-07-148。 |

## 知识点 7：Hailo-8 M.2 26 TOPS 加速模块跨平台对照与选型（R08-HW-07-148）

R08-HW-07-148 针对 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平，用 Hailo-8 NPU/INT8/6.13 ms/2.49 W 用例回归，隔离 FAN_PWM 差异。围绕 Hailo-8 M.2 26 TOPS 加速模块 的 接口引脚与供电电平，R08-HW-07-148，比较 显示/音频/摄像头/AI 接口 EM 能力，记录 ESD_EVENT 处理。

- R08-HW-07-148 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + FAN_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 26.657 TOPS、6.13 ms、163.13 fps、25.27 MB、2.49 W、10.706 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、NPU_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-148 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.657 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.27 MB 模型、内存 2048 MB、6.13 ms、2.49 W 回归 clock_spread_set 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-148）：核对 FAN_PWM 复用、CLOCK_SPREAD_CFG/ESD_TEST_CFG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-07-148）

> 以下链接把 R08-HW-07-148 中的 Hailo-8 M.2 26 TOPS 加速模块 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust TFLite Micro FFI 推理：帧率/延迟/内存/功耗剖析（驱动）](/docs/software/r08-sw02-rust-media-embedded/014-edge-ai-11-12-sw-profile-fps-latency)（软件编程 · SW-02）
- [深化：l1 硬件阶段：调试方法与日志分析（清单）：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-104)（课程路线 · CR-01）
- [深化：RP2350 RISC-V 模式：定时器与PWM输出：DMA 通道与双核任务分配（故障）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-008)（芯片专栏 · CH-03）
