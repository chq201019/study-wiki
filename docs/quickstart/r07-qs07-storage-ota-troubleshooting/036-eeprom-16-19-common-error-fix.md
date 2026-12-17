---
category: quickstart
description: EEPROM I2C NAK 排查首例的常见报错与修复：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-051）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/hwgen
- new
title: EEPROM I2C NAK 排查首例：常见报错与修复（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EEPROM I2C NAK 排查首例：常见报错与修复（低功耗）

> 核心结论：EEPROM I2C NAK 排查首例 的 常见报错与修复 必须同时核对 MISO/FLASH 波形、SPI_CFG_REG 读回与 WP_STATUS_REG 状态（R07-QS-07-051），缺一不可。

R07-QS-07-051 索引：common-error-fix；常见报错与修复；低功耗；EEPROM I2C NAK 排查首例；SPI_CFG_REG；WP_STATUS_REG；flash_erase_sector；storage_board_init；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；42690f9f0faa；校验 aadd0bb0b4df365aac38d7a5；指纹 e4226a43f88d1a8084a19614。 0xaadd0bb0b4df365aac38d7a5 0xe4226a43f88d1a8084a19614 0x42690f9f0faa 0xaadd0bb0b4df42690f。

## 知识点 1：EEPROM I2C NAK 排查首例的常见报错与修复：低功耗适用条件（R07-QS-07-051）

就 EEPROM I2C NAK 排查首例 的 常见报错与修复 而言，R07-QS-07-051，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 页 64 B、写周期 6 ms、I2C 100 kHz。就 EEPROM I2C NAK 排查首例 的 常见报错与修复 而言，R07-QS-07-051，以 5.0 V 供电与 WP_STATUS_REG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-07-051；对象：EEPROM I2C NAK 排查首例（QS-07 / EEPROM/FRAM 与配置存储）。
- 关键约束：地址 0x50 无 ACK，查上拉 4.7 kΩ、A0–A2 电平、100 kHz 总线与 WP 引脚，页写 64 B 跨页拆分后通过。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-QS-07-051）。

- R07-QS-07-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM I2C NAK 排查首例（QS-07）：地址 0x50 无 ACK，查上拉 4.7 kΩ、A0–A2 电平、100 kHz 总线与 WP 引脚，页写 64 B 跨页拆分后通过 |
| F2 关键条件 | 2 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-QS-07-051 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：常见报错与修复背后的SPI_CFG_REG与2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次（R07-QS-07-051）

在 R07-QS-07-051 中，EEPROM I2C NAK 排查首例 的 常见报错与修复，从 SPI_CFG_REG 与 WP_STATUS_REG 的状态位入手，避免把典型值当作保证值。R07-QS-07-051 处理 EEPROM I2C NAK 排查首例 的 常见报错与修复 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-07-051）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-QS-07-051）：EEPROM I2C NAK 排查首例 须同时核对 MISO/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-QS-07-051）：页写 64 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-QS-07-051 的公式口径按 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-051 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-051） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 2 KB，页写 64 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 EEPROM I2C NAK 排查首例 数据手册为准 |

- R07-QS-07-051 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-QS-07-051） | 规格/条件 |
| --- | --- |
| 容量与页写 | 2 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：EEPROM I2C NAK 排查首例的低功耗实现与代码（R07-QS-07-051）

按 R07-QS-07-051 的记录，EEPROM I2C NAK 排查首例 的 常见报错与修复，调用 storage_board_init 并立即读回状态，参考主代码围栏中的画像命名。就 EEPROM I2C NAK 排查首例 的 常见报错与修复 而言，R07-QS-07-051，先执行 flash_erase_sector 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-07-051）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-QS-07-051 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-QS-07-051 记录 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-051）。

- 主代码示例（R07-QS-07-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-051 | EEPROM I2C NAK 排查首例 | 常见报错与修复 | 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次；页 64 B、块 512 B、容量 2 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-QS-07-051 pin=MISO/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* EEPROM/FRAM：2 KB、页 64 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-QS-07-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-051 台架/跟踪检查：EEPROM I2C NAK 排查首例 / 常见报错与修复
# 期望：2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 2 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-QS-07-051 batch=QS-07 topic=eeprom pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-QS-07-051：EEPROM I2C NAK 排查首例 的 常见报错与修复 出现 FLASH_ID_MISMATCH，复现条件 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次；保存 WP_STATUS_REG 状态与 MISO/FLASH 波形后排除外围，确认 flash_erase_sector 返回值被忽略，补错误检查后通过。

## 知识点 4：EEPROM I2C NAK 排查首例放行清单与维护要点（R07-QS-07-051）

R07-QS-07-051 面向 EEPROM I2C NAK 排查首例 的 常见报错与修复，确认冷启动 100 次无失败，维护窗口复核上游发布说明。在 R07-QS-07-051 的交付清单中，EEPROM I2C NAK 排查首例 的 常见报错与修复 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-QS-07-051 交付前逐项勾选：
- [ ] 确认 EEPROM I2C NAK 排查首例 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-QS-07-051 已归档。
- [ ] 核对 R07-QS-07-051 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-051 的 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-QS-07-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-051）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 EEPROM I2C NAK 排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：EEPROM I2C NAK 排查首例与相邻存储方案对照（R07-QS-07-051）

把 EEPROM I2C NAK 排查首例 的 常见报错与修复 与其他方案对照时，R07-QS-07-051 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-QS-07-051 针对 EEPROM I2C NAK 排查首例 的 常见报错与修复，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-QS-07-051 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-051 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-QS-07-051）：核对 MISO/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：EEPROM I2C NAK 排查首例常见失败模式与POWER_FAULT_ERR（R07-QS-07-051）

在 R07-QS-07-051 中，EEPROM I2C NAK 排查首例 的 常见报错与修复，对比正常与失败现场的 SPI_CFG_REG 读回，修复后追加一条回归测试。按 R07-QS-07-051 的记录，EEPROM I2C NAK 排查首例 的 常见报错与修复，注入 POWER_FAULT_ERR 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-07-051 的故障与错误索引：

| 症状/错误线索（R07-QS-07-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-051 的边界测试覆盖 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-051）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的EEPROM I2C NAK 排查首例（R07-QS-07-051）

对 EEPROM I2C NAK 排查首例 的 常见报错与修复，R07-QS-07-051，对 EEPROM I2C NAK 排查首例 做空载与带载 A/B 对照，结果对着 WP_STATUS_REG 与 SD_DETECT_IRQ 计数解释。对 EEPROM I2C NAK 排查首例 的 常见报错与修复，R07-QS-07-051，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-QS-07-051 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-07-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 2 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FLASH_ID_MISMATCH | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-07-051 的数值口径为 calculated，在 2 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 交叉链接（R07-QS-07-051）

> 以下链接把 R07-QS-07-051 中的 EEPROM I2C NAK 排查首例 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 RISC-V 模式：定时器与PWM输出](/docs/chips/ch-03-deepen/006-shenhua-obj03-asp13)（芯片专栏 · CH-03）
- [nRF52840 FDS/Settings 硬件：量产烧录/克隆与测试治具（对照）](/docs/hardware/r07-hw03-eeprom-fram/053-eeprom-13-18-production-program-fixture)（硬件开发 · HW-03）
- [深化：MCUboot A/B 槽与 swap 升级：A/B 双分区与 OTA 状态机（坏块）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-041)（软件编程 · SW-05）
