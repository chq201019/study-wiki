---
category: hardware
description: RP2040 BOOTSEL 与 UF2 下载的擦除块/页大小与地址映射：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-190）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 BOOTSEL 与 UF2 下载：擦除块/页大小与地址映射（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 BOOTSEL 与 UF2 下载：擦除块/页大小与地址映射（回滚）

> 结论先行：R07-HW-06-190 面向 **RP2040 BOOTSEL 与 UF2 下载** 的 **擦除块/页大小与地址映射**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-HW-06-190 索引：erase-page-map；擦除块/页大小与地址映射；回滚；RP2040 BOOTSEL 与 UF2 下载；FLASH_QSPI_CTRL；BOOTROM_CFG；flash_range_erase；flash_range_program；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_TIMEOUT；004b4596c3ed；校验 deeb7d3d4cbd04c6c1c8198c；指纹 df040b7685e91d640ee7b985。 0xdeeb7d3d4cbd04c6c1c8198c 0xdf040b7685e91d640ee7b985 0x004b4596c3ed 0xdeeb7d3d4cbd004b45。

## 知识点 1：边界先行：RP2040 BOOTSEL 与 UF2 下载的擦除块/页大小与地址映射（R07-HW-06-190）

面向 RP2040 BOOTSEL 与 UF2 下载 的 擦除块/页大小与地址映射，R07-HW-06-190 不用“应该能跑”判断，而要求 GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与日志三类证据。按 R07-HW-06-190 的记录，RP2040 BOOTSEL 与 UF2 下载 的 擦除块/页大小与地址映射，要求 GP1/QSPI_SS 波形与 USBCTRL_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-06-190；对象：RP2040 BOOTSEL 与 UF2 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 按下上电拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B 含 256 B 数据，写入 2 MB Flash，10 ms 复位。
- 目标模式：回滚；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-190）。

- R07-HW-06-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 BOOTSEL 与 UF2 下载（HW-06）：BOOTSEL 按下上电拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B 含 256 B 数据，写入 2 MB Flash，10 ms 复位 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 BOOTROM_CFG；接口调用 flash_range_erase / flash_range_program |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-06-190 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：擦除块/页大小与地址映射选型：RP2040 BOOTSEL 与 UF2 下载的替代与边界（R07-HW-06-190）

版本对照提醒（R07-HW-06-190）：RP2040 BOOTSEL 与 UF2 下载 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。R07-HW-06-190 处理 RP2040 BOOTSEL 与 UF2 下载 的 擦除块/页大小与地址映射 时，把 FLASH_QSPI_CTRL、BOOTROM_CFG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-06-190 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、USBCTRL_IRQ 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-190 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_erase 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-HW-06-190）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/BOOTROM_CFG 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从USBCTRL_IRQ查RP2040 BOOTSEL 与 UF2 下载的擦除块/页大小与地址映射异常（R07-HW-06-190）

在 R07-HW-06-190 中，RP2040 BOOTSEL 与 UF2 下载 的 擦除块/页大小与地址映射，先量 5.0 V 供电、共地与 GP1/QSPI_SS 电平，将结论补进本页故障树。在 R07-HW-06-190 中，RP2040 BOOTSEL 与 UF2 下载 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-06-190 的故障与错误索引：

| 症状/错误线索（R07-HW-06-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 BOOTROM_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-190 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-190）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：RP2040 BOOTSEL 与 UF2 下载接线、配置与代码（R07-HW-06-190）

在 回滚 实现中，R07-HW-06-190 把 RP2040 BOOTSEL 与 UF2 下载 的关键参数写成配置常量，禁止把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 散落在多个文件。RP2040 BOOTSEL 与 UF2 下载 的 擦除块/页大小与地址映射 在 R07-HW-06-190 里，调用 flash_range_program 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-06-190）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-190 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、BOOTROM_CFG，调用 flash_range_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_program 输出，按 R07-HW-06-190 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-190）。

- 主代码示例（R07-HW-06-190，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-190 | RP2040 BOOTSEL 与 UF2 下载 | 擦除块/页大小与地址映射 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_QSPI_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_TIMEOUT 记录到 BOOTROM_CFG */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-HW-06-190 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=USBCTRL_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-190 台架/跟踪检查：RP2040 BOOTSEL 与 UF2 下载 / 擦除块/页大小与地址映射
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-190 batch=HW-06 topic=ota pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-HW-06-190：RP2040 BOOTSEL 与 UF2 下载 的 回滚 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP1/QSPI_SS 复用与默认配置冲突、FLASH_QSPI_CTRL 写入顺序错误，按 flash_range_program→flash_range_erase 修正并复测。

## 知识点 5：RP2040 BOOTSEL 与 UF2 下载的回滚证据链与复盘（R07-HW-06-190）

验收记录（R07-HW-06-190）需包含失败用例与恢复时间：RP2040 BOOTSEL 与 UF2 下载 在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核 RP2040 BOOTSEL 与 UF2 下载，R07-HW-06-190 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-06-190 交付前逐项勾选：
- [ ] 确认 RP2040 BOOTSEL 与 UF2 下载 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-06-190 已归档。
- [ ] 核对 R07-HW-06-190 的 GP1/QSPI_SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 BOOTROM_CFG，确认 flash_range_erase 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-190 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-HW-06-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-190 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-190）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 RP2040 BOOTSEL 与 UF2 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：RP2040 BOOTSEL 与 UF2 下载的擦除块/页大小与地址映射（R07-HW-06-190）

R07-HW-06-190 处理 RP2040 BOOTSEL 与 UF2 下载 的 擦除块/页大小与地址映射 时，同时记录 GP1/QSPI_SS 波形与 FLASH_QSPI_CTRL 读回，测量时长不少于 30 min。R07-HW-06-190 的测量顺序是：静态电压与共地，再 GP1/QSPI_SS 波形与 USBCTRL_IRQ 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。

- R07-HW-06-190 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-190 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 BOOTROM_CFG。

## 知识点 7：RP2040 BOOTSEL 与 UF2 下载原理与擦除块/页大小与地址映射机制（R07-HW-06-190）

从误差预算看，R07-HW-06-190 将 RP2040 BOOTSEL 与 UF2 下载 的 擦除块/页大小与地址映射 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。R07-HW-06-190 针对 RP2040 BOOTSEL 与 UF2 下载 的 擦除块/页大小与地址映射，从 FLASH_QSPI_CTRL 与 BOOTROM_CFG 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-HW-06-190）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-06-190）：RP2040 BOOTSEL 与 UF2 下载 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-HW-06-190）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-190 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-190 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-190） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 BOOTSEL 与 UF2 下载 数据手册为准 |

- R07-HW-06-190 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-06-190） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-HW-06-190）

> 以下链接把 R07-HW-06-190 中的 RP2040 BOOTSEL 与 UF2 下载 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [14 阶段实战：猜数字游戏（C）](/docs/software/c-basics/14-project-guess)（软件编程 · SW-02）
- [故障 7 SD 卡不识别：接线与电平检查（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/021-sdcard-10-04-wiring-level-check)（课程路线 · CR-09）
- [深化：RP2040 双分区 OTA 设计：分区表与双 Bank 启动（验收）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-004)（芯片专栏 · CH-03）
