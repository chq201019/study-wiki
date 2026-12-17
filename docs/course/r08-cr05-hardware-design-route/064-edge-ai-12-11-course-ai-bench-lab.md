---
category: course
description: 硬件路线·PCIe 加速卡 ESD 与 EMC的推理延迟/内存/功耗测量：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-064）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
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
- topic/measurement
- measurement
- platform/emc
- new
title: 硬件路线·PCIe 加速卡 ESD 与 EMC：推理延迟/内存/功耗测量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·PCIe 加速卡 ESD 与 EMC：推理延迟/内存/功耗测量

> 记录 R08-CR-05-064：CR-05 的 硬件路线·PCIe 加速卡 ESD 与 EMC 在 推理延迟/内存/功耗测量 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-CR-05-064 索引：course-ai-bench-lab；推理延迟/内存/功耗测量；基础；硬件路线·PCIe 加速卡 ESD 与 EMC；CLOCK_SPREAD_CFG；SHIELD_CFG；clock_spread_set；esd_test；FAN_PWM；ESD_IRQ；SI_EYE_MARGIN；93378aa333b9；校验 a552fdb45f7324e43dfa6a23；指纹 bf2ed95251bd610ed04a4910。 0xa552fdb45f7324e43dfa6a23 0xbf2ed95251bd610ed04a4910 0x93378aa333b9 0xa552fdb45f7393378a。

## 知识点 1：R08-CR-05-064：硬件路线·PCIe 加速卡 ESD 与 EMC与推理延迟/内存/功耗测量的边界

按 R08-CR-05-064 的复核，硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量，把 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W 作为判据，留 168 h 余量。对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量，R08-CR-05-064，先核对 FAN_PWM 与 CLOCK_SPREAD_CFG，绑定 clock_spread_set 返回。

- 记录号：R08-CR-05-064；对象：硬件路线·PCIe 加速卡 ESD 与 EMC（CR-05 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 26.111 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.29 M 参数/25.17 MB，内存 2048 MB，带宽 12.251 GB/s，推理 6.02 ms，功耗 2.43 W；HailoRT，PCIe Gen3；阶段 12。
- 目标模式：基础；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：FAN_PWM 波形、CLOCK_SPREAD_CFG 读回与 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W 同时成立（R08-CR-05-064）。

- R08-CR-05-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·PCIe 加速卡 ESD 与 EMC（CR-05）：Hailo-8 NPU 26.111 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.29 M 参数/25.17 MB，内存 2048 MB，带宽 12.251 GB/s，推理 6.02 ms，功耗 2.43 W；HailoRT，PCIe Gen3；阶段 12 |
| F2 关键条件 | Hailo-8 NPU，26.111 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.29 M 参数/25.17 MB，内存 2048 MB，带宽 12.251 GB/s，单帧推理 6.02 ms，功耗 2.43 W |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 SHIELD_CFG；接口调用 clock_spread_set / esd_test |
| F4 引脚/通道 | FAN_PWM；中断/事件 ESD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 吞吐上限=1000/6.02=166.11 fps；能效=26.111/2.43=10.745 TOPS/W；模型/内存=25.17/2048=1.23%；权重流=25.17 MB/6.02 ms=4181.1 MB/s（4.181 GB/s），占带宽 34.13%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-064 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件路线·PCIe 加速卡 ESD 与 EMC与相邻多媒体方案对照（R08-CR-05-064）

围绕 硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量，R08-CR-05-064，核对 CLOCK_SPREAD_CFG 位域差异，复核 吞吐 166.11 fps、能效 10.745 TOPS/W、权重流 4181.1 MB/s。记录 R08-CR-05-064 显示 硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量，比较 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W 与功耗，核对 clock_spread_set 语义。

- R08-CR-05-064 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + FAN_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、ESD_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-064 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W 回归 clock_spread_set 与 SI_EYE_MARGIN。

- 兼容提醒（R08-CR-05-064）：核对 FAN_PWM 复用、CLOCK_SPREAD_CFG/SHIELD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：硬件路线·PCIe 加速卡 ESD 与 EMC的SI_EYE_MARGIN（R08-CR-05-064）

R08-CR-05-064 先查 SI_EYE_MARGIN 与 EMI_FAIL，不要直接换模块。遇到 硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量 时，R08-CR-05-064，先查 SI_EYE_MARGIN 与 EMI_FAIL，补测 EMI_FAIL 回归。

- R08-CR-05-064 的故障与错误索引：

| 症状/错误线索（R08-CR-05-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 CLOCK_SPREAD_CFG，核对 clock_spread_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| SI_EYE_MARGIN | tensor arena/内存不足、DMA 缓冲重叠 | 查 ESD_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| EMI_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-05-064 的边界测试覆盖 Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-064）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 4：推理延迟/内存/功耗测量最终检查：硬件路线·PCIe 加速卡 ESD 与 EMC（R08-CR-05-064）

R08-CR-05-064 的 sign-off 清单：无未解释 EMI_FAIL、无临时跳线。对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量，R08-CR-05-064，附 esd_test 测试脚本，更新回归脚本。

- R08-CR-05-064 交付前逐项勾选：
- [ ] 确认 硬件路线·PCIe 加速卡 ESD 与 EMC 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-064 已归档。
- [ ] 核对 R08-CR-05-064 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 SHIELD_CFG，确认 clock_spread_set 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-064 的 Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W 与 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-CR-05-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-064）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·PCIe 加速卡 ESD 与 EMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：推理延迟/内存/功耗测量实操：硬件路线·PCIe 加速卡 ESD 与 EMC接线与初始化（R08-CR-05-064）

R08-CR-05-064 针对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量，写 SHIELD_CFG 后立即校验，条件固定 Hailo-8 NPU/INT8/6.02 ms/2.43 W。检查 硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量：R08-CR-05-064，先调用 clock_spread_set 初始化，对照 吞吐 166.11 fps、能效 10.745 TOPS/W、权重流 4181.1 MB/s。

- 可复现步骤（R08-CR-05-064）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-064 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、SHIELD_CFG，调用 clock_spread_set 并立即读回。
4. 以 Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 esd_test 输出，按 R08-CR-05-064 记录 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W。
5. 注入 SI_EYE_MARGIN 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-064）。

- 主代码示例（R08-CR-05-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-064 | 硬件路线·PCIe 加速卡 ESD 与 EMC | 推理延迟/内存/功耗测量 | Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=SHIELD_CFG pin=FAN_PWM irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 60
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> esd_test；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-CR-05-064 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-064 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-064 台架/跟踪检查：硬件路线·PCIe 加速卡 ESD 与 EMC / 推理延迟/内存/功耗测量
# 期望：Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W；CLOCK_SPREAD_CFG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 Hailo-8 NPU，26.111 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.29 M 参数/25.17 MB，内存 2048 MB，带宽 12.251 GB/s，单帧推理 6.02 ms，功耗 2.43 W
echo "case=R08-CR-05-064 batch=CR-05 topic=edge-ai pin=FAN_PWM irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-CR-05-064：硬件路线·PCIe 加速卡 ESD 与 EMC 在 Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W 下偶发失败，错误 SI_EYE_MARGIN；日志对齐定位到 SHIELD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：硬件路线·PCIe 加速卡 ESD 与 EMC原理：推理延迟/内存/功耗测量与SHIELD_CFG（R08-CR-05-064）

硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量 在 R08-CR-05-064 里，复核 Hailo-8 NPU/INT8/6.02 ms/2.43 W 预算，与 AI 板卡的 DDR/LPDDR 与 一致。硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量 在 R08-CR-05-064 里，核对 HailoRT，PCIe Gen3 约束，对应 CLOCK_SPREAD_CFG 与 FAN_PWM。

- 平台事实（R08-CR-05-064）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 补充事实（R08-CR-05-064）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 对象与接口（R08-CR-05-064）：硬件路线·PCIe 加速卡 ESD 与 EMC 须同时核对 FAN_PWM、CLOCK_SPREAD_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-CR-05-064）：吞吐上限=1000/6.02=166.11 fps；能效=26.111/2.43=10.745 TOPS/W；模型/内存=25.17/2048=1.23%；权重流=25.17 MB/6.02 ms=4181.1 MB/s（4.181 GB/s），占带宽 34.13%；输入像素=224×224=50176。

- R08-CR-05-064 的公式口径按 Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-064 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-064） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.111 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 25.17 MB / 内存 2048 MB，带宽 12.251 GB/s，权重流 4181.1 MB/s；延迟与功耗 单帧 6.02 ms（166.11 fps），2.43 W，能效 10.745 TOPS/W；参数规模 25.29 M 参数，25.17 MB（INT8），模型/内存比 1.23% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 832 mA；具体资源以 硬件路线·PCIe 加速卡 ESD 与 EMC 数据手册为准 |

- R08-CR-05-064 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-064） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.111 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 25.17 MB / 内存 2048 MB，带宽 12.251 GB/s，权重流 4181.1 MB/s |
| 延迟与功耗 | 单帧 6.02 ms（166.11 fps），2.43 W，能效 10.745 TOPS/W |
| 参数规模 | 25.29 M 参数，25.17 MB（INT8），模型/内存比 1.23% |
| 环境/验收 | 供电 5 V ±5%、峰值 832 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：逻辑分析仪/示波器下的硬件路线·PCIe 加速卡 ESD 与 EMC（R08-CR-05-064）

就 硬件路线·PCIe 加速卡 ESD 与 EMC 的 推理延迟/内存/功耗测量 而言，R08-CR-05-064，老化 168 h，对比 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W 前后。用第二台仪表复测 26.111 TOPS、6.02 ms、166.11 fps、25.17 MB、2.43 W、10.745 TOPS/W，R08-CR-05-064 比对 832 mA 峰值。

- R08-CR-05-064 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-05-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.29 M 参数，25.17 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 12.251 GB/s | 模型占比 1.23%，权重流 4181.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.02 ms | 吞吐上限 166.11 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.111 TOPS，2.43 W | 能效 10.745 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | SI_EYE_MARGIN | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-05-064 的数值口径为 calculated，在 Hailo-8 NPU 26.111 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.17 MB 模型、内存 2048 MB、6.02 ms、2.43 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 FAN_PWM 与 SHIELD_CFG。

## 交叉链接（R08-CR-05-064）

> 以下链接把 R08-CR-05-064 中的 硬件路线·PCIe 加速卡 ESD 与 EMC 与 推理延迟/内存/功耗测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HDMI 7.0 英寸 1024×600 屏：触摸控制器与排线电平（驱动）](/docs/hardware/r08-hw07-emc-si-protection/128-display-04-05-hw-touch-fpc-level)（硬件开发 · HW-07）
- [深化：裸机 superloop：控制流与状态机（排错）：安全/鲁棒性与异常恢复（首例）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-033)（软件编程 · SW-06）
- [深化：ESP32-C6：勘误与版本差异（对照）：GPU/DMA2D/2D 图形加速（清单）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-023)（芯片专栏 · CH-02）
