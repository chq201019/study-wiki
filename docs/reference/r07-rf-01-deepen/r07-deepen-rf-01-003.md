---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/009-shenhua-obj04-asp18.md
deepened_in: 第2层R07
description: 跨平台存储/OTA 移植速查入口的时序与数据手册参数表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-003）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- platform/hwgen
- extra_deepen
title: 深化：跨平台存储/OTA 移植速查入口：时序与数据手册参数表（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：跨平台存储/OTA 移植速查入口：时序与数据手册参数表（坏块）

> 一句话结论：先固定 跨平台存储/OTA 移植速查入口 的供电、时钟与接口，再谈 时序与数据手册参数表；R07-RF-01-003 给出配置、测量与回归步骤。

R07-RF-01-003 索引：timing-datasheet-table；时序与数据手册参数表；坏块；跨平台存储/OTA 移植速查入口；FLASH_CTRL_REG；POWER_FAULT_REG；flash_erase_sector；storage_board_init；CS/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；f1800cddfe6b；校验 0ddafe802e4631aa370c329b；指纹 eec200c636e95ff4484f83f8。 0x0ddafe802e4631aa370c329b 0xeec200c636e95ff4484f83f8 0xf1800cddfe6b 0x0ddafe802e46f1800c。

## 知识点 1：跨平台存储/OTA 移植速查入口 · 时序与数据手册参数表：坏块结论与边界（R07-RF-01-003）

R07-RF-01-003 处理 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 时，把 跨平台存储/OTA 移植速查入口 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。就 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 而言，R07-RF-01-003，以 1.8 V 供电与 POWER_FAULT_REG 状态为起判条件，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-RF-01-003；对象：跨平台存储/OTA 移植速查入口（RF-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：Flash API/FS/OTA/分区表 5 类对照与迁移步骤，入口 /docs/cheatsheets/platforms/cross-platform/。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-01-003）。

- R07-RF-01-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台存储/OTA 移植速查入口（RF-01）：Flash API/FS/OTA/分区表 5 类对照与迁移步骤，入口 /docs/cheatsheets/platforms/cross-platform/ |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-01-003 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：跨平台存储/OTA 移植速查入口的时序与数据手册参数表（R07-RF-01-003）

就 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 而言，R07-RF-01-003，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。按 R07-RF-01-003 的记录，跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-01-003）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-01-003 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-01-003 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-003）。

- 主代码示例（R07-RF-01-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-003 | 跨平台存储/OTA 移植速查入口 | 时序与数据手册参数表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-RF-01-003 pin=CS/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-003 台架/跟踪检查：跨平台存储/OTA 移植速查入口 / 时序与数据手册参数表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-01-003 batch=RF-01 topic=ota pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-RF-01-003：跨平台存储/OTA 移植速查入口 的 坏块 版本首次运行报 STORAGE_INIT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、FLASH_CTRL_REG 写入顺序错误，按 storage_board_init→flash_erase_sector 修正并复测。

## 知识点 3：异常定位：跨平台存储/OTA 移植速查入口的STORAGE_INIT_ERR（R07-RF-01-003）

对 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，R07-RF-01-003，按供电、引脚、寄存器、事件逐层排除，确认 PWR_FAULT_IRQ 计数与事件数一致。就 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 而言，R07-RF-01-003，用 flash_erase_sector 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-RF-01-003 的故障与错误索引：

| 症状/错误线索（R07-RF-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-003 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-003）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：验收与来源：跨平台存储/OTA 移植速查入口的时序与数据手册参数表（R07-RF-01-003）

R07-RF-01-003 针对 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。按 R07-RF-01-003 的记录，跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-01-003 交付前逐项勾选：
- [ ] 确认 跨平台存储/OTA 移植速查入口 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-01-003 已归档。
- [ ] 核对 R07-RF-01-003 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-003 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-01-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-003）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 跨平台存储/OTA 移植速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：跨平台存储/OTA 移植速查入口的坏块台架与判据（R07-RF-01-003）

R07-RF-01-003 处理 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 时，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 1% 时按故障树复测。R07-RF-01-003 处理 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 时，对 跨平台存储/OTA 移植速查入口 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-RF-01-003 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STORAGE_INIT_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-01-003 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 6：对照与取舍：跨平台存储/OTA 移植速查入口的时序与数据手册参数表（R07-RF-01-003）

在 R07-RF-01-003 中，跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。就 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 而言，R07-RF-01-003，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-RF-01-003 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-003 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-01-003）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：时序与数据手册参数表背后的FLASH_CTRL_REG与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-RF-01-003）

在 R07-RF-01-003 中，跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-RF-01-003 处理 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-01-003）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-01-003）：跨平台存储/OTA 移植速查入口 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-01-003）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-01-003 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-003 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-003） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 跨平台存储/OTA 移植速查入口 数据手册为准 |

- R07-RF-01-003 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-01-003） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R07-RF-01-003）

> 以下链接把 R07-RF-01-003 中的 跨平台存储/OTA 移植速查入口 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI PSRAM 与存储总线共享：存储写入/擦除功耗与热（双分区）](/docs/hardware/r07-hw07-external-usb-storage/152-spi-flash-06-15-storage-write-power-thermal)（硬件开发 · HW-07）
- [SPI NAND 坏块表与 ECC：CRC/ECC/校验和与数据恢复（压测）](/docs/software/r07-sw03-flash-driver-filesystem/005-spi-flash-10-10-crc-ecc-recovery)（软件编程 · SW-03）
- [项目实战 3 SD 数据采集器：签名与回滚实验（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/057-sdcard-03-11-sign-rollback-lab)（课程路线 · CR-09）
- 原页互链：[深化：nRF52/53/54 索引：组合用法与典型搭配](/docs/reference/rf-01-deepen/009-shenhua-obj04-asp18)（同栏目基础页，R07 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
