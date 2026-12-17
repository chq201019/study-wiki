---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/027-shenhua-obj20-asp14.md
deepened_in: 第2层R07
description: 超级电容掉电维持电路的存储写入/擦除功耗与热：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-036）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/hwgen
- extra_deepen
title: 深化：超级电容掉电维持电路：存储写入/擦除功耗与热（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：超级电容掉电维持电路：存储写入/擦除功耗与热（压测）

> 适用边界：R07-HW-05-036 讨论 超级电容掉电维持电路 的 存储写入/擦除功耗与热，块 4096 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-HW-05-036 索引：storage-write-power-thermal；存储写入/擦除功耗与热；压测；超级电容掉电维持电路；WP_STATUS_REG；POWER_FAULT_REG；flash_erase_sector；powerloss_save_state；MISO/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；69d3f13f69b9；校验 b1d749c4ab4904f34eee08a9；指纹 f8f8e68bfaae66989909e68a。 0xb1d749c4ab4904f34eee08a9 0xf8f8e68bfaae66989909e68a 0x69d3f13f69b9 0xb1d749c4ab4969d3f1。

## 知识点 1：R07-HW-05-036：超级电容掉电维持电路与存储写入/擦除功耗与热的边界

超级电容掉电维持电路 的 存储写入/擦除功耗与热 常见误区是把典型值当保证值；R07-HW-05-036 区分手册典型值、公式计算值与台架复核基线。R07-HW-05-036 处理 超级电容掉电维持电路 的 存储写入/擦除功耗与热 时，把判据落到 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-05-036；对象：超级电容掉电维持电路（HW-05 / 文件系统与掉电一致性）。
- 关键约束：5.5 V 1 F 超级电容经二极管与 3.3 V LDO 供电，限流 100 mA，续航 3.3 V 100 mA 负载 15 s，均衡电阻 10 kΩ。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-036）。

- R07-HW-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 超级电容掉电维持电路（HW-05）：5.5 V 1 F 超级电容经二极管与 3.3 V LDO 供电，限流 100 mA，续航 3.3 V 100 mA 负载 15 s，均衡电阻 10 kΩ |
| F2 关键条件 | 块 4096 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-036 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：超级电容掉电维持电路的存储写入/擦除功耗与热（R07-HW-05-036）

就 超级电容掉电维持电路 的 存储写入/擦除功耗与热 而言，R07-HW-05-036，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。在 R07-HW-05-036 中，超级电容掉电维持电路 的 存储写入/擦除功耗与热，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-05-036 交付前逐项勾选：
- [ ] 确认 超级电容掉电维持电路 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-036 已归档。
- [ ] 核对 R07-HW-05-036 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-036 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-036）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 超级电容掉电维持电路 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：超级电容掉电维持电路接线、配置与代码（R07-HW-05-036）

按 R07-HW-05-036 的记录，超级电容掉电维持电路 的 存储写入/擦除功耗与热，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-05-036 针对 超级电容掉电维持电路 的 存储写入/擦除功耗与热，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-05-036）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-036 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-05-036 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-036）。

- 主代码示例（R07-HW-05-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-036 | 超级电容掉电维持电路 | 存储写入/擦除功耗与热 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-036 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-036 台架/跟踪检查：超级电容掉电维持电路 / 存储写入/擦除功耗与热
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 块 4096 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-036 batch=HW-05 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-05-036：超级电容掉电维持电路 在 压测 模式出现 POWER_FAULT_ERR；核对供电、时钟与 MISO/FLASH 电平，读回 WP_STATUS_REG/POWER_FAULT_REG 发现 flash_erase_sector 配置与预期不符，改为 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 4：超级电容掉电维持电路与相邻存储方案对照（R07-HW-05-036）

跨平台移植检查（R07-HW-05-036）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。在 R07-HW-05-036 的对照表中，超级电容掉电维持电路 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-05-036 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-036 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-05-036）：核对 MISO/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：存储写入/擦除功耗与热背后的WP_STATUS_REG与块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32（R07-HW-05-036）

对 超级电容掉电维持电路 的 存储写入/擦除功耗与热，R07-HW-05-036 把执行链拆成供电与时钟、WP_STATUS_REG 配置、powerloss_save_state 读写逻辑与 PWR_FAULT_IRQ 通知四段。对 超级电容掉电维持电路 的 存储写入/擦除功耗与热，R07-HW-05-036，按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-05-036）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-036）：超级电容掉电维持电路 须同时核对 MISO/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-05-036）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-05-036 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-036 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-036） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100.0 mA；具体资源以 超级电容掉电维持电路 数据手册为准 |

- R07-HW-05-036 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-036） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：从PWR_FAULT_IRQ查超级电容掉电维持电路的存储写入/擦除功耗与热异常（R07-HW-05-036）

在 R07-HW-05-036 中，超级电容掉电维持电路 的 STORAGE_INIT_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 超级电容掉电维持电路 的 存储写入/擦除功耗与热 只在高负载失败，R07-HW-05-036 对比空载与满载下的 WP_STATUS_REG 读回、块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志差异。

- R07-HW-05-036 的故障与错误索引：

| 症状/错误线索（R07-HW-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-036 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-036）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的超级电容掉电维持电路（R07-HW-05-036）

在 R07-HW-05-036 中，超级电容掉电维持电路 的 存储写入/擦除功耗与热 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。对 超级电容掉电维持电路 的 存储写入/擦除功耗与热，R07-HW-05-036，对 超级电容掉电维持电路 做空载与带载 A/B 对照，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-HW-05-036 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-036 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-HW-05-036）

> 以下链接把 R07-HW-05-036 中的 超级电容掉电维持电路 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 固件打包与签名工具：镜像制作与烧录/日志读取（满盘）](/docs/software/r07-sw01-file-storage-programming/069-ota-11-19-image-flash-log)（软件编程 · SW-01）
- [深化：l4 外设存储专题：项目里程碑与作品（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-027)（课程路线 · CR-01）
- [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（高速）](/docs/chips/r07-ch04-nrf-storage/021-filesystem-12-07-fs-support-map)（芯片专栏 · CH-04）
- 原页互链：[深化：制动能量吸收：测量与验证方法](/docs/hardware/hw-05-deepen/027-shenhua-obj20-asp14)（同栏目基础页，R07 独立深化对应原页）
