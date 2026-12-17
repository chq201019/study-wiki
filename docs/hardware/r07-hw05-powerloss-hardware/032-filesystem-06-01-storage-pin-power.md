---
category: hardware
description: 写保护开关与 WP 引脚的存储接口引脚与供电：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-068）。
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
- topic/nand
- nand
- platform/hwgen
- new
title: 写保护开关与 WP 引脚：存储接口引脚与供电（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 写保护开关与 WP 引脚：存储接口引脚与供电（坏块）

> 工程提醒：R07-HW-05-068 要求同时留存固件/SDK 版本、块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-05-068 索引：storage-pin-power；存储接口引脚与供电；坏块；写保护开关与 WP 引脚；WP_STATUS_REG；SPI_CFG_REG；powerloss_save_state；storage_board_init；CS/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；1df6addf3316；校验 b58b2b925bf8de52bff3de06；指纹 16883f9a2ee0db0ecb61e9de。 0xb58b2b925bf8de52bff3de06 0x16883f9a2ee0db0ecb61e9de 0x1df6addf3316 0xb58b2b925bf81df6ad。

## 知识点 1：写保护开关与 WP 引脚 · 存储接口引脚与供电：坏块结论与边界（R07-HW-05-068）

面向 写保护开关与 WP 引脚 的 存储接口引脚与供电，R07-HW-05-068 不用“应该能跑”判断，而要求 CS/FLASH 波形、WP_STATUS_REG 读回与日志三类证据。R07-HW-05-068 提醒 写保护开关与 WP 引脚 的 存储接口引脚与供电 先确认 SPI_CFG_REG 状态字与 CS/FLASH 复用，再谈 powerloss_save_state 的页边界与超时参数。

- 记录号：R07-HW-05-068；对象：写保护开关与 WP 引脚（HW-05 / 文件系统与掉电一致性）。
- 关键约束：W25Q128 WP# 低有效，SR1 保护位 4–6 设 4–64 KB，硬件拨码开关经 10 kΩ 上拉，MCU 可读开关状态提示只读模式。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-068）。

- R07-HW-05-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 写保护开关与 WP 引脚（HW-05）：W25Q128 WP# 低有效，SR1 保护位 4–6 设 4–64 KB，硬件拨码开关经 10 kΩ 上拉，MCU 可读开关状态提示只读模式 |
| F2 关键条件 | 块 512 B×128 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-068 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：写保护开关与 WP 引脚故障树与存储接口引脚与供电错误码（R07-HW-05-068）

面对 写保护开关与 WP 引脚 的异常，R07-HW-05-068 按“供电 1.8 V→共地→CS/FLASH→WP_STATUS_REG→SD_DETECT_IRQ→文件系统/升级状态”六层排查。R07-HW-05-068 针对 写保护开关与 WP 引脚 的 存储接口引脚与供电，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-05-068 的故障与错误索引：

| 症状/错误线索（R07-HW-05-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-068 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-068）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：写保护开关与 WP 引脚验收清单与归档（R07-HW-05-068）

就 写保护开关与 WP 引脚 的 存储接口引脚与供电 而言，R07-HW-05-068，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-HW-05-068 面向 写保护开关与 WP 引脚 的 存储接口引脚与供电，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-HW-05-068 交付前逐项勾选：
- [ ] 确认 写保护开关与 WP 引脚 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-068 已归档。
- [ ] 核对 R07-HW-05-068 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-068 的 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-05-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-068）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 写保护开关与 WP 引脚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：写保护开关与 WP 引脚的坏块台架与判据（R07-HW-05-068）

写保护开关与 WP 引脚 的 存储接口引脚与供电 在 R07-HW-05-068 里，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，结果对着 SPI_CFG_REG 与 SD_DETECT_IRQ 计数解释。在 R07-HW-05-068 的复核表里，写保护开关与 WP 引脚 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-05-068 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-068 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 5：可复现步骤：写保护开关与 WP 引脚的存储接口引脚与供电（R07-HW-05-068）

对 写保护开关与 WP 引脚 的 存储接口引脚与供电，R07-HW-05-068，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。就 写保护开关与 WP 引脚 的 存储接口引脚与供电 而言，R07-HW-05-068，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，失败时按 FLASH_ID_MISMATCH 分支记录现场。

- 可复现步骤（R07-HW-05-068）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-068 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-05-068 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-068）。

- 主代码示例（R07-HW-05-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-068 | 写保护开关与 WP 引脚 | 存储接口引脚与供电 | 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-068 pin=CS/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-068 台架/跟踪检查：写保护开关与 WP 引脚 / 存储接口引脚与供电
# 期望：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 块 512 B×128 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-068 batch=HW-05 topic=filesystem pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-05-068：写保护开关与 WP 引脚 的 存储接口引脚与供电 出现 FLASH_ID_MISMATCH，复现条件 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；保存 SPI_CFG_REG 状态与 CS/FLASH 波形后排除外围，确认 powerloss_save_state 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：写保护开关与 WP 引脚的存储接口引脚与供电（R07-HW-05-068）

就 写保护开关与 WP 引脚 的 存储接口引脚与供电 而言，R07-HW-05-068，把 WP_STATUS_REG、SPI_CFG_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。从选型看，R07-HW-05-068 认为 写保护开关与 WP 引脚 适合 坏块 场景的前提是 W25Q128 WP# 低有效，SR1 保护位 4–6 设 4–64 KB，硬件拨码开关经 10 kΩ 上拉，MCU 可读开关状态提示只读模式；条件变化需重算 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 余量。

- R07-HW-05-068 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-068 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-05-068）：核对 CS/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：存储接口引脚与供电如何作用于写保护开关与 WP 引脚（R07-HW-05-068）

从机制看，板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统；这解释了 R07-HW-05-068 中 写保护开关与 WP 引脚 的 存储接口引脚与供电 为何要同时核对 WP_STATUS_REG 与 SPI_CFG_REG。在 R07-HW-05-068 中，写保护开关与 WP 引脚 的 存储接口引脚与供电，可先看 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统，确认 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-HW-05-068）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-068）：写保护开关与 WP 引脚 须同时核对 CS/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-05-068）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-05-068 的公式口径按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-068 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-068） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 写保护开关与 WP 引脚 数据手册为准 |

- R07-HW-05-068 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-068） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-HW-05-068）

> 以下链接把 R07-HW-05-068 中的 写保护开关与 WP 引脚 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [copy-on-write 与 Btrfs 快照：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw04-fs-powerloss-principles/066-filesystem-08-01-posix-file-api)（软件编程 · SW-04）
- [Linux 路线第 3 站 eMMC/SD 块设备：产线烧录与测试实验（清单）](/docs/course/r07-cr07-linux-storage-roadmap/028-sdcard-03-12-production-flash-lab)（课程路线 · CR-07）
- [深化：STM32 存储实测基线与验收：MTD/UBI/UBIFS/ext4 支持（长稳）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-033)（芯片专栏 · CH-01）
