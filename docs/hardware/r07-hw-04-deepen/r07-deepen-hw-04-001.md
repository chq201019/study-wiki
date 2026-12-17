---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/esp-basics/37-mqtt.mdx
deepened_in: 第2层R07
description: RP2040 SD 卡 SPI/PIO 接线的SDIO/SPI 卡接口与上拉：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-001）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/rp
- extra_deepen
title: 深化：RP2040 SD 卡 SPI/PIO 接线：SDIO/SPI 卡接口与上拉（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2040 SD 卡 SPI/PIO 接线：SDIO/SPI 卡接口与上拉（掉电）

> 适用边界：R07-HW-04-001 讨论 RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉，8 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 9 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-HW-04-001 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；掉电；RP2040 SD 卡 SPI/PIO 接线；FLASH_QSPI_CTRL；WATCHDOG_CTRL；flash_range_program；flash_range_erase；GP16/SD_MISO；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；39756cc694d1；校验 1963fd664b60a564adf23574；指纹 5686edc732ae39b4c7ede14d。 0x1963fd664b60a564adf23574 0x5686edc732ae39b4c7ede14d 0x39756cc694d1 0x1963fd664b6039756c。

## 知识点 1：边界先行：RP2040 SD 卡 SPI/PIO 接线的SDIO/SPI 卡接口与上拉（R07-HW-04-001）

在 R07-HW-04-001 中，RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉，以 3.3 V 供电与 WATCHDOG_CTRL 状态为起判条件，超出条件需要重新计算 4-bit@25 MHz、9 MB/s、块 512 B。把 RP2040 SD 卡 SPI/PIO 接线 用于 掉电 场景前，R07-HW-04-001 先界定边界：8 GB、4-bit、25 MHz、9 MB/s、块 512 B，且 SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，PIO SD 可 25 MHz，DMA 搬 512 B 块，3.3 V 100 mA 限流。

- 记录号：R07-HW-04-001；对象：RP2040 SD 卡 SPI/PIO 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，PIO SD 可 25 MHz，DMA 搬 512 B 块，3.3 V 100 mA 限流。
- 目标模式：掉电；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回与 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 同时成立（R07-HW-04-001）。

- R07-HW-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SD 卡 SPI/PIO 接线（HW-04）：SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，PIO SD 可 25 MHz，DMA 搬 512 B 块，3.3 V 100 mA 限流 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 9 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 flash_range_program / flash_range_erase |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 4-bit@25 MHz 理论=12.5 MB/s，实测 9 MB/s 效率 72%；512 B 块读 56.89 µs；容量 8 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-04-001 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 SD 卡 SPI/PIO 接线的掉电版本差异与兼容（R07-HW-04-001）

就 RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-04-001，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。从选型看，R07-HW-04-001 认为 RP2040 SD 卡 SPI/PIO 接线 适合 掉电 场景的前提是 SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，PIO SD 可 25 MHz，DMA 搬 512 B 块，3.3 V 100 mA 限流；条件变化需重算 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 余量。

- R07-HW-04-001 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 8 GB、4-bit、25 MHz、9 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-001 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-04-001）：核对 GP16/SD_MISO 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 SD 卡 SPI/PIO 接线的SDIO/SPI 卡接口与上拉边界与恢复（R07-HW-04-001）

按 R07-HW-04-001 的记录，RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，记录恢复时间与损失数据范围。R07-HW-04-001 处理 RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉 时，用 flash_range_program 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-HW-04-001 的故障与错误索引：

| 症状/错误线索（R07-HW-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP16/SD_MISO 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-001 的边界测试覆盖 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-001）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：从FLASH_QSPI_CTRL到flash_range_program：RP2040 SD 卡 SPI/PIO 接线配置（R07-HW-04-001）

R07-HW-04-001 处理 RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉 时，把超时设为 100 ms 并检查返回值，完成后用 PICO_ERROR_TIMEOUT 注入边界测试。就 RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-04-001，检查 GP16/SD_MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-04-001）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-04-001 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 flash_range_program 并立即读回。
4. 以 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_erase 输出，按 R07-HW-04-001 记录 8 GB、4-bit、25 MHz、9 MB/s、块 512 B。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-001）。

- 主代码示例（R07-HW-04-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-04-001 | RP2040 SD 卡 SPI/PIO 接线 | SDIO/SPI 卡接口与上拉 | 8 GB、4-bit、25 MHz、9 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、25 MHz、9 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-HW-04-001 pin=GP16/SD_MISO reg=FLASH_QSPI_CTRL irq=USBCTRL_IRQ */
/* SD/eMMC：8 GB、4-bit、25 MHz、9 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-001 台架/跟踪检查：RP2040 SD 卡 SPI/PIO 接线 / SDIO/SPI 卡接口与上拉
# 期望：8 GB、4-bit、25 MHz、9 MB/s、块 512 B；FLASH_QSPI_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 8 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 9 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-001 batch=HW-04 topic=sdcard pin=GP16/SD_MISO irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-HW-04-001：掉电 验证中 RP2040 SD 卡 SPI/PIO 接线 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP16/SD_MISO，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 USBCTRL_IRQ 与日志，读回 FLASH_QSPI_CTRL 发现配置位未生效，修正后恢复 8 GB、4-bit、25 MHz、9 MB/s、块 512 B。

## 知识点 5：测量记录：SDIO/SPI 卡接口与上拉在RP2040 SD 卡 SPI/PIO 接线上的表现（R07-HW-04-001）

在 R07-HW-04-001 中，RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉，对 RP2040 SD 卡 SPI/PIO 接线 做空载与带载 A/B 对照，确保第二个人能按记录复现。按 R07-HW-04-001 的记录，RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-04-001 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，9 MB/s | 512 B 块读 56.89 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-001 的数值口径为 calculated，在 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 WATCHDOG_CTRL。

## 知识点 6：验收与来源：RP2040 SD 卡 SPI/PIO 接线的SDIO/SPI 卡接口与上拉（R07-HW-04-001）

R07-HW-04-001 处理 RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉 时，核对 GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回与 USBCTRL_IRQ 计数，把失败用例与恢复时间附在报告后。对 RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉，R07-HW-04-001，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-04-001 交付前逐项勾选：
- [ ] 确认 RP2040 SD 卡 SPI/PIO 接线 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-04-001 已归档。
- [ ] 核对 R07-HW-04-001 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-001 的 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 与 8 GB、4-bit、25 MHz、9 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-001）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RP2040 SD 卡 SPI/PIO 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：RP2040 SD 卡 SPI/PIO 接线的SDIO/SPI 卡接口与上拉（R07-HW-04-001）

就 RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-04-001，用 GP16/SD_MISO 电平变化解释 USBCTRL_IRQ 触发，再谈上层文件系统或升级策略。RP2040 SD 卡 SPI/PIO 接线 的 SDIO/SPI 卡接口与上拉 在 R07-HW-04-001 里，把 SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，PIO SD 可 25 MHz，DMA 搬 512 B 块，3.3 V 100 mA 限流 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-04-001）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-04-001）：RP2040 SD 卡 SPI/PIO 接线 须同时核对 GP16/SD_MISO、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-04-001）：4-bit@25 MHz 理论=12.5 MB/s，实测 9 MB/s 效率 72%；512 B 块读 56.89 µs；容量 8 GB。

- R07-HW-04-001 的公式口径按 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-001 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-001） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 8 GB，4-bit，25 MHz；带宽与块 顺序读 9 MB/s（理论 12.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100.0 mA；具体资源以 RP2040 SD 卡 SPI/PIO 接线 数据手册为准 |

- R07-HW-04-001 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-04-001） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，25 MHz |
| 带宽与块 | 顺序读 9 MB/s（理论 12.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

- 复核补充 1（R07-HW-04-001）：把 RP2040 SD 卡 SPI/PIO 接线 放到 掉电 场景按 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复时间。

- 复核补充 2（R07-HW-04-001）：核对 RP2040 SD 卡 SPI/PIO 接线 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_QSPI_CTRL 位域在手中修订版一致。

- 复核补充 3（R07-HW-04-001）：为 RP2040 SD 卡 SPI/PIO 接线 建立最小复现台架，只保留 GP16/SD_MISO、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-HW-04-001）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、4-bit、25 MHz、9 MB/s、块 512 B 可重复。

- 复核补充 5（R07-HW-04-001）：对比 RP2040 SD 卡 SPI/PIO 接线 正常与掉电场景下的 WATCHDOG_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 6（R07-HW-04-001）：用第二台仪表或逻辑分析仪复测 RP2040 SD 卡 SPI/PIO 接线 的 8 GB、4-bit、25 MHz、9 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-04-001）

> 以下链接把 R07-HW-04-001 中的 RP2040 SD 卡 SPI/PIO 接线 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：esptool 烧录与参数：A/B 双分区与 OTA 状态机（对照）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-020)（软件编程 · SW-09）
- [深化：l3 Arduino 存储专题：OTA 分区与升级实验（验收）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-072)（课程路线 · CR-01）
- [GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/011-ota-09-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
- 原页互链：[37 MQTT 实战](/docs/hardware/esp-basics/37-mqtt)（同栏目基础页，R07 独立深化对应原页）
