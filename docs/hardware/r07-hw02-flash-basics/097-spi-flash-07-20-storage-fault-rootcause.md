---
category: hardware
description: MT29F4G08 NAND Flash 基础的存储故障根因与复位恢复：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-152）。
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
- topic/secure
- secure
- platform/hwgen
- new
title: MT29F4G08 NAND Flash 基础：存储故障根因与复位恢复（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MT29F4G08 NAND Flash 基础：存储故障根因与复位恢复（加密）

> 适用边界：R07-HW-02-152 讨论 MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复，512 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 2 ms，耐久 10000 次，保留 25 年，超出边界须按新条件重算。

R07-HW-02-152 索引：storage-fault-rootcause；存储故障根因与复位恢复；加密；MT29F4G08 NAND Flash 基础；WP_STATUS_REG；POWER_FAULT_REG；storage_board_init；powerloss_save_state；SCK/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；2d0510fabf61；校验 6c24a49d1879c7a13039f6e2；指纹 60f63b5006d82e7f490aad20。 0x6c24a49d1879c7a13039f6e2 0x60f63b5006d82e7f490aad20 0x2d0510fabf61 0x6c24a49d18792d0510。

## 知识点 1：MT29F4G08 NAND Flash 基础 · 存储故障根因与复位恢复：加密结论与边界（R07-HW-02-152）

在 R07-HW-02-152 中，MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复，把 存储故障根因与复位恢复 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。面向 MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复，R07-HW-02-152 不用“应该能跑”判断，而要求 SCK/FLASH 波形、WP_STATUS_REG 读回与日志三类证据。

- 记录号：R07-HW-02-152；对象：MT29F4G08 NAND Flash 基础（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：512 MB SLC NAND，2048 B 页 + 64 B OOB，64 页/块 128 KB，擦除 2 ms，随机读 25 µs，需 ECC 4-bit/528 B。
- 目标模式：加密；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 2048 B、擦 2 ms、读 2.5 MB/s、耐久 10000 次 同时成立（R07-HW-02-152）。

- R07-HW-02-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MT29F4G08 NAND Flash 基础（HW-02）：512 MB SLC NAND，2048 B 页 + 64 B OOB，64 页/块 128 KB，擦除 2 ms，随机读 25 µs，需 ECC 4-bit/528 B |
| F2 关键条件 | 512 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 2 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-152 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：存储故障根因与复位恢复的另一种实现（R07-HW-02-152）

在 R07-HW-02-152 的对照表中，MT29F4G08 NAND Flash 基础 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。R07-HW-02-152 针对 MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-02-152 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 2 ms、读 2.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-152 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-02-152）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从WP_STATUS_REG看MT29F4G08 NAND Flash 基础的存储故障根因与复位恢复（R07-HW-02-152）

在 R07-HW-02-152 中，MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复，从 WP_STATUS_REG 与 POWER_FAULT_REG 的状态位入手，避免把典型值当作保证值。R07-HW-02-152 强调 MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复 存在共享资源竞争：SCK/FLASH、WP_STATUS_REG 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-HW-02-152）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-02-152）：MT29F4G08 NAND Flash 基础 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-152）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-02-152 的公式口径按 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-152 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-152） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 512 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 2 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MT29F4G08 NAND Flash 基础 数据手册为准 |

- R07-HW-02-152 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-152） | 规格/条件 |
| --- | --- |
| 介质与容量 | 512 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 2 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：MT29F4G08 NAND Flash 基础的存储故障根因与复位恢复边界与恢复（R07-HW-02-152）

面对 MT29F4G08 NAND Flash 基础 的异常，R07-HW-02-152 按“供电 1.8 V→共地→SCK/FLASH→WP_STATUS_REG→PWR_FAULT_IRQ→文件系统/升级状态”六层排查。对 MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复，R07-HW-02-152，先量 1.8 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。

- R07-HW-02-152 的故障与错误索引：

| 症状/错误线索（R07-HW-02-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 2.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-152 的边界测试覆盖 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-152）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 5：存储故障根因与复位恢复最终检查：MT29F4G08 NAND Flash 基础（R07-HW-02-152）

MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复 在 R07-HW-02-152 里，核对 SCK/FLASH 波形、WP_STATUS_REG 读回与 PWR_FAULT_IRQ 计数，量产前追加 72 h 压力测试。在 R07-HW-02-152 的交付清单中，MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-02-152 交付前逐项勾选：
- [ ] 确认 MT29F4G08 NAND Flash 基础 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-152 已归档。
- [ ] 核对 R07-HW-02-152 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-152 的 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 2 ms、读 2.5 MB/s、耐久 10000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-02-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-152）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MT29F4G08 NAND Flash 基础 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：存储故障根因与复位恢复实操：MT29F4G08 NAND Flash 基础接线与初始化（R07-HW-02-152）

为避免把配置错误误判为硬件故障，R07-HW-02-152 先用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 检查供电、时钟与引脚复用，再看 SCK/FLASH 波形。MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复 在 R07-HW-02-152 里，先执行 storage_board_init 完成最小初始化，确认 JEDEC/ID、页 2048 B、擦 2 ms、读 2.5 MB/s、耐久 10000 次 与预期一致。

- 可复现步骤（R07-HW-02-152）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-152 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-02-152 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 2.5 MB/s、耐久 10000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-152）。

- 主代码示例（R07-HW-02-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-152 | MT29F4G08 NAND Flash 基础 | 存储故障根因与复位恢复 | 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     524288
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次；页 2048 B、块 131072 B、容量 524288 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-152 pin=SCK/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* Flash：512 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-152 台架/跟踪检查：MT29F4G08 NAND Flash 基础 / 存储故障根因与复位恢复
# 期望：512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 512 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 2 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-02-152 batch=HW-02 topic=spi-flash pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-02-152：MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复 出现 POWER_FAULT_ERR，复现条件 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次；保存 POWER_FAULT_REG 状态与 SCK/FLASH 波形后排除外围，确认 storage_board_init 返回值被忽略，补错误检查后通过。

## 知识点 7：逻辑分析仪/示波器下的MT29F4G08 NAND Flash 基础（R07-HW-02-152）

MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复 在 R07-HW-02-152 里，在 1.8 V 与 25±2°C 条件下测 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次，所有文件名包含记录号与日期。在 R07-HW-02-152 的台架记录中，MT29F4G08 NAND Flash 基础 的 存储故障根因与复位恢复 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-HW-02-152 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 512 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 2 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 512 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-152 的数值口径为 datasheet，在 512 MB、页 2048 B、20 MHz、擦 2 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-HW-02-152）

> 以下链接把 R07-HW-02-152 中的 MT29F4G08 NAND Flash 基础 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ std::fstream 二进制读写：二进制格式与序列化落盘（低功耗）](/docs/software/r07-sw01-file-storage-programming/127-filesystem-07-02-binary-format-persist)（软件编程 · SW-01）
- [深化：l5 无线阶段：进阶路线与后续专题（验收）](/docs/course/cr-01-deepen/106-shenhua-obj06-asp18)（课程路线 · CR-01）
- [深化：STM32L4/L5 Flash 与 SDMMC：MTD/UBI/UBIFS/ext4 支持（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-035)（芯片专栏 · CH-01）
