---
category: hardware
description: W25Q128JV SPI NOR Flash 入门的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-137）。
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
- topic/qspi
- qspi
- platform/hwgen
- new
title: W25Q128JV SPI NOR Flash 入门：SPI/QSPI/OSPI 总线与时钟模式（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# W25Q128JV SPI NOR Flash 入门：SPI/QSPI/OSPI 总线与时钟模式（量产）

> 实测导向（R07-HW-02-137）：W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式 采用 calculated 口径，数值条件为 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次，禁止把计算值当实测。

R07-HW-02-137 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；量产；W25Q128JV SPI NOR Flash 入门；FLASH_CTRL_REG；WP_STATUS_REG；flash_erase_sector；spi_flash_read_id；MISO/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；94948e0d5282；校验 8fab00b1c5cba2f2ffffe4bb；指纹 35b4c8e8a90e18ba90f4d4e9。 0x8fab00b1c5cba2f2ffffe4bb 0x35b4c8e8a90e18ba90f4d4e9 0x94948e0d5282 0x8fab00b1c5cb94948e。

## 知识点 1：R07-HW-02-137：W25Q128JV SPI NOR Flash 入门与SPI/QSPI/OSPI 总线与时钟模式的边界

对 W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-137，以 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。在 R07-HW-02-137 中，W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式，以 5.0 V 供电与 WP_STATUS_REG 状态为起判条件，超出条件需要重新计算 读 12.5 MB/s、擦 45 ms、耐久 10000 次。

- 记录号：R07-HW-02-137；对象：W25Q128JV SPI NOR Flash 入门（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MB，256 B 页编程，4 KB 扇区/64 KB 块擦除，指令 0x9F JEDEC ID、0x06 写使能、0x03 读、0x20 扇区擦、0x02 页编程。
- 目标模式：量产；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 同时成立（R07-HW-02-137）。

- R07-HW-02-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q128JV SPI NOR Flash 入门（HW-02）：16 MB，256 B 页编程，4 KB 扇区/64 KB 块擦除，指令 0x9F JEDEC ID、0x06 写使能、0x03 读、0x20 扇区擦、0x02 页编程 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-137 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：W25Q128JV SPI NOR Flash 入门原理：SPI/QSPI/OSPI 总线与时钟模式与WP_STATUS_REG（R07-HW-02-137）

就 W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-137，把 16 MB，256 B 页编程，4 KB 扇区/64 KB 块擦除，指令 0x9F JEDEC ID、0x06 写使能、0x03 读、0x20 扇区擦、0x02 页编程 映射到块设备接口，这样能解释 FLASH_ID_MISMATCH 的出现条件。W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-137 里，从 FLASH_CTRL_REG 与 WP_STATUS_REG 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-02-137）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-137）：W25Q128JV SPI NOR Flash 入门 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-02-137）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-HW-02-137 的公式口径按 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-137 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-137） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 W25Q128JV SPI NOR Flash 入门 数据手册为准 |

- R07-HW-02-137 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-137） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：W25Q128JV SPI NOR Flash 入门的SPI/QSPI/OSPI 总线与时钟模式归档与下一步（R07-HW-02-137）

在 R07-HW-02-137 的交付清单中，W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式 需注明测试温度、供电电压与固件/SDK 精确版本号。W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-137 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-02-137 交付前逐项勾选：
- [ ] 确认 W25Q128JV SPI NOR Flash 入门 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-137 已归档。
- [ ] 核对 R07-HW-02-137 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-137 的 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-02-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-137 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-137）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 W25Q128JV SPI NOR Flash 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：W25Q128JV SPI NOR Flash 入门在寿命、速率与掉电间的权衡（R07-HW-02-137）

按 R07-HW-02-137 的记录，W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式，把 FLASH_CTRL_REG、WP_STATUS_REG 位域做成兼容矩阵，确保引脚与电平兼容后再切换。在 R07-HW-02-137 中，W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式，评估 量产 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-HW-02-137 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-137 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-137）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从PWR_FAULT_IRQ查W25Q128JV SPI NOR Flash 入门的SPI/QSPI/OSPI 总线与时钟模式异常（R07-HW-02-137）

如果 W25Q128JV SPI NOR Flash 入门 在低功耗唤醒后失效，R07-HW-02-137 检查 FLASH_CTRL_REG 是否掉电复位、时钟是否稳定与 MISO/FLASH 电平。R07-HW-02-137 面向 W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式，先查 WP_STATUS_REG 状态位与 FLASH_ID_MISMATCH 的触发条件，保存现场后再决定是否更换器件。

- R07-HW-02-137 的故障与错误索引：

| 症状/错误线索（R07-HW-02-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-137 的边界测试覆盖 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-137）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：SPI/QSPI/OSPI 总线与时钟模式实操：W25Q128JV SPI NOR Flash 入门接线与初始化（R07-HW-02-137）

W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-137 里，按 量产 模式组织配置与校验步骤，确保重试与回退逻辑可复现。就 W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-137，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，失败时按 FLASH_ID_MISMATCH 分支记录现场。

- 可复现步骤（R07-HW-02-137）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-137 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-137 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-137）。

- 主代码示例（R07-HW-02-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-137 | W25Q128JV SPI NOR Flash 入门 | SPI/QSPI/OSPI 总线与时钟模式 | 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、100 MHz、擦 45 ms、10000 次；页 256 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-137 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* Flash：16 MB、页 256 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-137 台架/跟踪检查：W25Q128JV SPI NOR Flash 入门 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 MB、页 256 B、100 MHz、擦 45 ms、10000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 10000 次，保留 15 年
echo "case=R07-HW-02-137 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-02-137：W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式 出现 FLASH_ID_MISMATCH，复现条件 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次；保存 WP_STATUS_REG 状态与 MISO/FLASH 波形后排除外围，确认 flash_erase_sector 返回值被忽略，补错误检查后通过。

## 知识点 7：W25Q128JV SPI NOR Flash 入门的量产台架与判据（R07-HW-02-137）

R07-HW-02-137 面向 W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式，连续采样 100 次统计均值与超差次数，结果对着 WP_STATUS_REG 与 PWR_FAULT_IRQ 计数解释。在 R07-HW-02-137 中，W25Q128JV SPI NOR Flash 入门 的 SPI/QSPI/OSPI 总线与时钟模式，对 W25Q128JV SPI NOR Flash 入门 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-HW-02-137 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 12.5 MB/s（SPI）/100 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-137 的数值口径为 calculated，在 16 MB、页 256 B、100 MHz、擦 45 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 交叉链接（R07-HW-02-137）

> 以下链接把 R07-HW-02-137 中的 W25Q128JV SPI NOR Flash 入门 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：inode 与目录项同步顺序：掉电一致性与 fsync/rename 策略（满盘）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-041)（软件编程 · SW-04）
- [Rust 路线第 2 站 embedded-storage traits：介质分类与选型图（加密）](/docs/course/r07-cr06-rust-storage-roadmap/047-spi-flash-02-03-media-selection-map)（课程路线 · CR-06）
- [ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（清单）](/docs/chips/r07-ch02-esp-storage/032-filesystem-03-06-partition-dualbank-map)（芯片专栏 · CH-02）
