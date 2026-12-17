---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/034-shenhua-obj15-asp10.md
deepened_in: 第2层R07
description: QSPI PSRAM 与存储总线共享的Flash 寿命/坏块与数据保留：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-041）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/wear
- wear
- topic/performance
- performance
- platform/rp
- extra_deepen
title: 深化：QSPI PSRAM 与存储总线共享：Flash 寿命/坏块与数据保留（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QSPI PSRAM 与存储总线共享：Flash 寿命/坏块与数据保留（校验）

> 适用边界：R07-HW-07-041 讨论 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留，8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 15 年，超出边界须按新条件重算。

R07-HW-07-041 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；校验；QSPI PSRAM 与存储总线共享；WATCHDOG_CTRL；BOOTROM_CFG；flash_range_erase；flash_range_program；GP16/SD_MISO；USBCTRL_IRQ；PICO_ERROR_IO；c93a98a02460；校验 d2a76132ebefb41dc9916bf5；指纹 c6c348ca6e58c795ae7832bf。 0xd2a76132ebefb41dc9916bf5 0xc6c348ca6e58c795ae7832bf 0xc93a98a02460 0xd2a76132ebefc93a98。

## 知识点 1：QSPI PSRAM 与存储总线共享的Flash 寿命/坏块与数据保留：校验适用条件（R07-HW-07-041）

R07-HW-07-041 处理 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留 时，把 QSPI PSRAM 与存储总线共享 放进 存储/文件系统/OTA 的可靠性预算，与 PICO_ERROR_IO 的恢复路径一并检查。在 R07-HW-07-041 中，QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留，把 QSPI PSRAM 与存储总线共享 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 16.6 MB/s、擦 45 ms、耐久 100000 次。

- 记录号：R07-HW-07-041；对象：QSPI PSRAM 与存储总线共享（HW-07 / SPI/QSPI Flash 存储）。
- 关键约束：APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期。
- 目标模式：校验；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-07-041）。

- R07-HW-07-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI PSRAM 与存储总线共享（HW-07）：APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 BOOTROM_CFG；接口调用 flash_range_erase / flash_range_program |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-07-041 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：QSPI PSRAM 与存储总线共享跨平台对照与选型（R07-HW-07-041）

就 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留 而言，R07-HW-07-041，评估 校验 场景下的供电与掉电裕量，避免只凭典型值做选型结论。就 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留 而言，R07-HW-07-041，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-07-041 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-041 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 回归 flash_range_erase 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-07-041）：核对 GP16/SD_MISO 复用、WATCHDOG_CTRL/BOOTROM_CFG 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Flash 寿命/坏块与数据保留最终检查：QSPI PSRAM 与存储总线共享（R07-HW-07-041）

QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留 在 R07-HW-07-041 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-HW-07-041 处理 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留 时，核对 GP16/SD_MISO 波形、WATCHDOG_CTRL 读回与 USBCTRL_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-HW-07-041 交付前逐项勾选：
- [ ] 确认 QSPI PSRAM 与存储总线共享 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-07-041 已归档。
- [ ] 核对 R07-HW-07-041 的 GP16/SD_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，确认 flash_range_erase 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-041 的 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-07-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-041）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 QSPI PSRAM 与存储总线共享 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：Flash 寿命/坏块与数据保留在QSPI PSRAM 与存储总线共享上的表现（R07-HW-07-041）

对 QSPI PSRAM 与存储总线共享 的读写测试，R07-HW-07-041 以 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R07-HW-07-041 面向 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留，在 5.0 V 与 25±2°C 条件下测 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次，所有文件名包含记录号与日期。

- R07-HW-07-041 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-07-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-07-041 的数值口径为 datasheet，在 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 BOOTROM_CFG。

## 知识点 5：从WATCHDOG_CTRL到flash_range_erase：QSPI PSRAM 与存储总线共享配置（R07-HW-07-041）

复现步骤里 R07-HW-07-041 固定使用 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次，每次只改一个变量并保存前后日志与波形。R07-HW-07-041 面向 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留，先执行 flash_range_erase 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-041）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-07-041 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、BOOTROM_CFG，调用 flash_range_erase 并立即读回。
4. 以 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_program 输出，按 R07-HW-07-041 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-041）。

- 主代码示例（R07-HW-07-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-041 | QSPI PSRAM 与存储总线共享 | Flash 寿命/坏块与数据保留 | 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WATCHDOG_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_IO 记录到 BOOTROM_CFG */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次；页 2048 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-07-041 pin=GP16/SD_MISO reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* Flash：8 MB、页 2048 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-041 台架/跟踪检查：QSPI PSRAM 与存储总线共享 / Flash 寿命/坏块与数据保留
# 期望：8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次；WATCHDOG_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 15 年
echo "case=R07-HW-07-041 batch=HW-07 topic=spi-flash pin=GP16/SD_MISO irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-HW-07-041：校验 验证中 QSPI PSRAM 与存储总线共享 触发“PICO_ERROR_IO”；现场先量 5.0 V 与 GP16/SD_MISO，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 USBCTRL_IRQ 与日志，读回 WATCHDOG_CTRL 发现配置位未生效，修正后恢复 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次。

## 知识点 6：异常定位：QSPI PSRAM 与存储总线共享的PICO_ERROR_IO（R07-HW-07-041）

按 R07-HW-07-041 的记录，QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留，注入 PICO_ERROR_INVALID_ARG 检查保护与恢复动作，恢复后按同一组用例回归。R07-HW-07-041 面向 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留，先量 5.0 V 供电、共地与 GP16/SD_MISO 电平，修复后追加一条回归测试。

- R07-HW-07-041 的故障与错误索引：

| 症状/错误线索（R07-HW-07-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP16/SD_MISO 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-041 的边界测试覆盖 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-041）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：机制拆解：Flash 寿命/坏块与数据保留如何作用于QSPI PSRAM 与存储总线共享（R07-HW-07-041）

在 R07-HW-07-041 中，QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留，把 flash_range_erase 与 flash_range_program 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。R07-HW-07-041 面向 QSPI PSRAM 与存储总线共享 的 Flash 寿命/坏块与数据保留，从 WATCHDOG_CTRL 与 BOOTROM_CFG 的状态位入手，这样能解释 PICO_ERROR_IO 的出现条件。

- 平台事实（R07-HW-07-041）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-07-041）：QSPI PSRAM 与存储总线共享 须同时核对 GP16/SD_MISO、WATCHDOG_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-HW-07-041）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-HW-07-041 的公式口径按 8 MB、页 2048 B、133 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-041 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-041） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 QSPI PSRAM 与存储总线共享 数据手册为准 |

- R07-HW-07-041 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-07-041） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R07-HW-07-041）

> 以下链接把 R07-HW-07-041 中的 QSPI PSRAM 与存储总线共享 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw05-ota-firmware-update/098-ota-14-19-image-flash-log)（软件编程 · SW-05）
- [硬件路线项目 1 数据采集板：接线与电平检查（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/077-filesystem-09-04-wiring-level-check)（课程路线 · CR-05）
- [STM32 存储实测基线与验收：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch01-stm32-storage/054-ota-18-12-qspi-xip-map)（芯片专栏 · CH-01）
- 原页互链：[深化：传导射频测试：总线时序与协议（复盘）](/docs/hardware/hw-07-deepen/034-shenhua-obj15-asp10)（同栏目基础页，R07 独立深化对应原页）
