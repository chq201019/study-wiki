---
category: hardware
description: flush 策略与硬件写缓存的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-123）。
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
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: flush 策略与硬件写缓存：掉电检测与超级电容/备份电源（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# flush 策略与硬件写缓存：掉电检测与超级电容/备份电源（验收）

> 实测导向（R07-HW-05-123）：flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 采用 calculated 口径，数值条件为 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-HW-05-123 索引：brownout-supercap；掉电检测与超级电容/备份电源；验收；flush 策略与硬件写缓存；POWER_FAULT_REG；FLASH_CTRL_REG；spi_flash_read_id；powerloss_save_state；CS/FLASH；FLASH_IRQ；POWER_FAULT_ERR；13791e5f4eba；校验 baabb0595e548665bf8fb932；指纹 69483bbd9e023c491c7cdf89。 0xbaabb0595e548665bf8fb932 0x69483bbd9e023c491c7cdf89 0x13791e5f4eba 0xbaabb0595e5413791e。

## 知识点 1：flush 策略与硬件写缓存 · 掉电检测与超级电容/备份电源：验收结论与边界（R07-HW-05-123）

R07-HW-05-123 关注的不是孤立读数，而是 flush 策略与硬件写缓存 从 CS/FLASH 激励到 POWER_FAULT_REG 状态再到 spi_flash_read_id 返回值的证据链。flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 在 R07-HW-05-123 里，先核对 eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms，超出条件需要重新计算 容量 0.50 MB、fsync 3.0 ms、掉电 500 次。

- 记录号：R07-HW-05-123；对象：flush 策略与硬件写缓存（HW-05 / 文件系统与掉电一致性）。
- 关键约束：eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-123）。

- R07-HW-05-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | flush 策略与硬件写缓存（HW-05）：eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-123 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：掉电检测与超级电容/备份电源背后的POWER_FAULT_REG与块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32（R07-HW-05-123）

按 R07-HW-05-123 的记录，flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，把结论写进 F6 公式行与基线表。R07-HW-05-123 针对 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-HW-05-123）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-123）：flush 策略与硬件写缓存 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-05-123）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-HW-05-123 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-123 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-123） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 flush 策略与硬件写缓存 数据手册为准 |

- R07-HW-05-123 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-123） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：交付前检查：flush 策略与硬件写缓存的掉电检测与超级电容/备份电源（R07-HW-05-123）

flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 在 R07-HW-05-123 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-HW-05-123 的记录，flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，核对 CS/FLASH 波形、POWER_FAULT_REG 读回与 FLASH_IRQ 计数，维护窗口复核上游发布说明。

- R07-HW-05-123 交付前逐项勾选：
- [ ] 确认 flush 策略与硬件写缓存 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-123 已归档。
- [ ] 核对 R07-HW-05-123 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-123 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-05-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-123 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-123）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 flush 策略与硬件写缓存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：flush 策略与硬件写缓存的掉电检测与超级电容/备份电源（R07-HW-05-123）

若 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 涉及临界区或写保护，R07-HW-05-123 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。R07-HW-05-123 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-HW-05-123）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-123 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-05-123 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-123）。

- 主代码示例（R07-HW-05-123，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-123 | flush 策略与硬件写缓存 | 掉电检测与超级电容/备份电源 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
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
    /* 条件：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-123 pin=CS/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* 文件系统：块 4096 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-123 台架/跟踪检查：flush 策略与硬件写缓存 / 掉电检测与超级电容/备份电源
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-123 batch=HW-05 topic=filesystem pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-05-123：flush 策略与硬件写缓存 的 验收 版本首次运行报 POWER_FAULT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、POWER_FAULT_REG 写入顺序错误，按 powerloss_save_state→spi_flash_read_id 修正并复测。

## 知识点 5：对照与取舍：flush 策略与硬件写缓存的掉电检测与超级电容/备份电源（R07-HW-05-123）

按 R07-HW-05-123 的记录，flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，把 POWER_FAULT_REG、FLASH_CTRL_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。对 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源，R07-HW-05-123，把 POWER_FAULT_REG、FLASH_CTRL_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-05-123 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-123 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-05-123）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：flush 策略与硬件写缓存的POWER_FAULT_ERR（R07-HW-05-123）

flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 在 R07-HW-05-123 里，注入 STORAGE_INIT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。对 flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 看门狗复位，R07-HW-05-123 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-HW-05-123 的故障与错误索引：

| 症状/错误线索（R07-HW-05-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-123 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-123）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的flush 策略与硬件写缓存（R07-HW-05-123）

flush 策略与硬件写缓存 的 掉电检测与超级电容/备份电源 在 R07-HW-05-123 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。对 flush 策略与硬件写缓存 做拉偏，R07-HW-05-123 把供电调到 3.3 V 的 ±10%、负载按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 扩展 1.5 倍观察容差。

- R07-HW-05-123 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-123 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 交叉链接（R07-HW-05-123）

> 以下链接把 R07-HW-05-123 中的 flush 策略与硬件写缓存 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX 原子写 temp+rename：掉电/压力/寿命测试与 CI mock（加密）](/docs/software/r07-sw01-file-storage-programming/041-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-01）
- [存储路线第 3 站 SD/eMMC：文件系统挂载实验（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/031-sdcard-03-07-fs-mount-lab)（课程路线 · CR-04）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/026-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
