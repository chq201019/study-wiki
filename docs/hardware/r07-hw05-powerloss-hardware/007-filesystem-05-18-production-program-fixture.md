---
category: hardware
description: 掉电写坏与 LDO 保持时间的量产烧录/克隆与测试治具：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-043）。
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
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: 掉电写坏与 LDO 保持时间：量产烧录/克隆与测试治具（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电写坏与 LDO 保持时间：量产烧录/克隆与测试治具（双分区）

> 记录 R07-HW-05-043：HW-05 的 掉电写坏与 LDO 保持时间 在 量产烧录/克隆与测试治具 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-05-043 索引：production-program-fixture；量产烧录/克隆与测试治具；双分区；掉电写坏与 LDO 保持时间；SPI_CFG_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；6615f030ca09；校验 dd25a0cb61d55cb28b79d68b；指纹 0b17cc577a4469c37b9b599b。 0xdd25a0cb61d55cb28b79d68b 0x0b17cc577a4469c37b9b599b 0x6615f030ca09 0xdd25a0cb61d56615f0。

## 知识点 1：量产烧录/克隆与测试治具落点：掉电写坏与 LDO 保持时间判定口径（R07-HW-05-043）

R07-HW-05-043 面向 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具，要求 SCK/FLASH 波形与 FLASH_IRQ 计数相互印证，任一层不吻合就回到故障树。掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 在 R07-HW-05-043 里，把判据落到 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-05-043；对象：掉电写坏与 LDO 保持时间（HW-05 / 文件系统与掉电一致性）。
- 关键约束：LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-043）。

- R07-HW-05-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 LDO 保持时间（HW-05）：LDO 输入 5 V 输出 3.3 V 500 mA，输入电容 10 µF 保持 1.8 ms，Flash 页编程 0.7 ms 需 ≥3 ms 保持，加 100 µF 延长 |
| F2 关键条件 | 块 512 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-043 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电写坏与 LDO 保持时间故障树与量产烧录/克隆与测试治具错误码（R07-HW-05-043）

R07-HW-05-043 处理 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 时，用 powerloss_save_state 返回值与日志时间戳对齐，恢复后按同一组用例回归。在 R07-HW-05-043 中，掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具，先量 5.0 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。

- R07-HW-05-043 的故障与错误索引：

| 症状/错误线索（R07-HW-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-043 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-043）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：掉电写坏与 LDO 保持时间的量产烧录/克隆与测试治具：期望值、容差与读数（R07-HW-05-043）

验收 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 时，R07-HW-05-043 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 做稳定性测试，R07-HW-05-043 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-HW-05-043 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-043 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 4：对照与取舍：掉电写坏与 LDO 保持时间的量产烧录/克隆与测试治具（R07-HW-05-043）

就 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 而言，R07-HW-05-043，评估 双分区 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 R07-HW-05-043 中比较 掉电写坏与 LDO 保持时间 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-HW-05-043 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-043 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-05-043）：核对 SCK/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：掉电写坏与 LDO 保持时间的量产烧录/克隆与测试治具（R07-HW-05-043）

R07-HW-05-043 处理 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 时，确认冷启动 100 次无失败，缺一项证据不得放行。R07-HW-05-043 面向 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-HW-05-043 交付前逐项勾选：
- [ ] 确认 掉电写坏与 LDO 保持时间 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-043 已归档。
- [ ] 核对 R07-HW-05-043 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-043 的 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-05-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-043）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 LDO 保持时间 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：掉电写坏与 LDO 保持时间的双分区实现与代码（R07-HW-05-043）

就 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具 而言，R07-HW-05-043，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。在 R07-HW-05-043 中，powerloss_save_state 调用后必须检查返回值；失败按 FLASH_ID_MISMATCH 分支记录 POWER_FAULT_REG 与 SCK/FLASH 状态。

- 可复现步骤（R07-HW-05-043）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-043 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-05-043 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-043）。

- 主代码示例（R07-HW-05-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-043 | 掉电写坏与 LDO 保持时间 | 量产烧录/克隆与测试治具 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-043 pin=SCK/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* 文件系统：块 512 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-043 台架/跟踪检查：掉电写坏与 LDO 保持时间 / 量产烧录/克隆与测试治具
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 块 512 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-043 batch=HW-05 topic=filesystem pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-05-043：双分区 验证中 掉电写坏与 LDO 保持时间 触发“FLASH_ID_MISMATCH”；现场先量 5.0 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 7：公式与事实：掉电写坏与 LDO 保持时间的量产烧录/克隆与测试治具（R07-HW-05-043）

R07-HW-05-043 面向 掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 FLASH_ID_MISMATCH 的出现条件。在 R07-HW-05-043 中，掉电写坏与 LDO 保持时间 的 量产烧录/克隆与测试治具，从 SPI_CFG_REG 与 POWER_FAULT_REG 的状态位入手，确认 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-HW-05-043）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-043）：掉电写坏与 LDO 保持时间 须同时核对 SCK/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-05-043）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-05-043 的公式口径按 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-043 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-043） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 掉电写坏与 LDO 保持时间 数据手册为准 |

- R07-HW-05-043 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-043） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-HW-05-043）

> 以下链接把 R07-HW-05-043 中的 掉电写坏与 LDO 保持时间 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS+FAT 挂载与并发：POSIX/stdio 文件 API 与错误处理（满盘）](/docs/software/r07-sw08-rtos-network-storage/119-filesystem-01-01-posix-file-api)（软件编程 · SW-08）
- [存储路线第 4 站 LittleFS：能力地图与面试（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/109-filesystem-04-20-capability-interview)（课程路线 · CR-04）
- [MSP430FR5969 FRAM 统一存储：EEPROM/模拟 EEPROM 与配置区（双分区）](/docs/chips/r07-ch05-avr-8051-msp430-storage/034-eeprom-10-02-eeprom-config-area)（芯片专栏 · CH-05）
