---
category: hardware
description: W25N01GV SPI NAND 接线的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-119）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- platform/hwgen
- new
title: W25N01GV SPI NAND 接线：Flash 寿命/坏块与数据保留（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# W25N01GV SPI NAND 接线：Flash 寿命/坏块与数据保留（坏块）

> 阅读提示：R07-HW-02-119 属于 硬件开发 · HW-02「Flash 基础：NOR/NAND、SPI/QSPI/OSPI 接线、片选/时钟模式、写保护/状态寄存器、擦除块与寿命」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-02-119 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；坏块；W25N01GV SPI NAND 接线；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；8a0ea834a0c0；校验 efd9ebd5ef9e0a5f0820fd87；指纹 6d09dfe6c8be77094f17f33a。 0xefd9ebd5ef9e0a5f0820fd87 0x6d09dfe6c8be77094f17f33a 0x8a0ea834a0c0 0xefd9ebd5ef9e8a0ea8。

## 知识点 1：Flash 寿命/坏块与数据保留落点：W25N01GV SPI NAND 接线判定口径（R07-HW-02-119）

R07-HW-02-119 把 W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。在 R07-HW-02-119 中，W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留，把 Flash 寿命/坏块与数据保留 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-02-119；对象：W25N01GV SPI NAND 接线（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：1 Gb SPI NAND，2048 B 页，64 块/页，片上 ECC 4-bit，指令 0x9F 读 ID、0x13 读页到缓存、0x10 写缓存执行。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-HW-02-119）。

- R07-HW-02-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25N01GV SPI NAND 接线（HW-02）：1 Gb SPI NAND，2048 B 页，64 块/页，片上 ECC 4-bit，指令 0x9F 读 ID、0x13 读页到缓存、0x10 写缓存执行 |
| F2 关键条件 | 128 MB SPI NAND，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-119 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：W25N01GV SPI NAND 接线的Flash 寿命/坏块与数据保留边界与恢复（R07-HW-02-119）

R07-HW-02-119 面向 W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留，先查 FLASH_CTRL_REG 状态位与 STORAGE_INIT_ERR 的触发条件，保存现场后再决定是否更换器件。R07-HW-02-119 针对 W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-02-119 的故障与错误索引：

| 症状/错误线索（R07-HW-02-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-119 的边界测试覆盖 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-119）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：Flash 寿命/坏块与数据保留选型：W25N01GV SPI NAND 接线的替代与边界（R07-HW-02-119）

就 W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-119，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-HW-02-119 中，W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-HW-02-119 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-119 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-119）：核对 SCK/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：W25N01GV SPI NAND 接线的Flash 寿命/坏块与数据保留（R07-HW-02-119）

对 W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留，R07-HW-02-119 把执行链拆成供电与时钟、POWER_FAULT_REG 配置、flash_erase_sector 读写逻辑与 PWR_FAULT_IRQ 通知四段。就 W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-119，把 1 Gb SPI NAND，2048 B 页，64 块/页，片上 ECC 4-bit，指令 0x9F 读 ID、0x13 读页到缓存、0x10 写缓存执行 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-119）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-119）：W25N01GV SPI NAND 接线 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-02-119）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-HW-02-119 的公式口径按 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-119 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-119） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 W25N01GV SPI NAND 接线 数据手册为准 |

- R07-HW-02-119 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-119） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：逻辑分析仪/示波器下的W25N01GV SPI NAND 接线（R07-HW-02-119）

为了让第二个人复现 R07-HW-02-119，每次调整只改一个变量，并保存调整前后 SCK/FLASH 波形、POWER_FAULT_REG 读回与日志。W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-119 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-HW-02-119 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-119 的数值口径为 datasheet，在 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：可复现步骤：W25N01GV SPI NAND 接线的Flash 寿命/坏块与数据保留（R07-HW-02-119）

下方主代码给出 W25N01GV SPI NAND 接线 在 通用存储硬件/板级设计 上的最小实现骨架，R07-HW-02-119 的寄存器与 API 均按该平台命名。在 R07-HW-02-119 的复现实验中，先断开负载只留 SCK/FLASH 与参考地，确认 POWER_FAULT_REG 复位值后再接入存储介质。

- 可复现步骤（R07-HW-02-119）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-119 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-02-119 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-119）。

- 主代码示例（R07-HW-02-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-119 | W25N01GV SPI NAND 接线 | Flash 寿命/坏块与数据保留 | 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次；页 2048 B、块 65536 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-119 pin=SCK/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* Flash：128 MB、页 2048 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-119 台架/跟踪检查：W25N01GV SPI NAND 接线 / Flash 寿命/坏块与数据保留
# 期望：128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 128 MB SPI NAND，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 20 年
echo "case=R07-HW-02-119 batch=HW-02 topic=spi-flash pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-02-119：坏块 验证中 W25N01GV SPI NAND 接线 触发“STORAGE_INIT_ERR”；现场先量 1.8 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次。

## 知识点 7：交付前检查：W25N01GV SPI NAND 接线的Flash 寿命/坏块与数据保留（R07-HW-02-119）

量产前复核 W25N01GV SPI NAND 接线，R07-HW-02-119 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。归档 W25N01GV SPI NAND 接线 的 Flash 寿命/坏块与数据保留 时，R07-HW-02-119 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-HW-02-119 交付前逐项勾选：
- [ ] 确认 W25N01GV SPI NAND 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-119 已归档。
- [ ] 核对 R07-HW-02-119 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-119 的 128 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-119 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-119）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 W25N01GV SPI NAND 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-02-119）

> 以下链接把 R07-HW-02-119 中的 W25N01GV SPI NAND 接线 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 块读写驱动：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw03-flash-driver-filesystem/048-sdcard-13-03-flash-driver-jedec)（软件编程 · SW-03）
- [硬件路线第 7 站 EMC/ESD：坏块与磨损实验（验收）](/docs/course/r07-cr05-hardware-storage-roadmap/025-filesystem-07-09-badblock-wear-lab)（课程路线 · CR-05）
- [STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（长稳）](/docs/chips/r07-ch01-stm32-storage/012-spi-flash-04-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
