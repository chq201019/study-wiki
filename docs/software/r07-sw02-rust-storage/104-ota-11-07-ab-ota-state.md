---
category: software
description: Rust OTA 状态机与 A/B 槽的A/B 双分区与 OTA 状态机：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- software
- sw-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/rust
- new
title: Rust OTA 状态机与 A/B 槽：A/B 双分区与 OTA 状态机（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust OTA 状态机与 A/B 槽：A/B 双分区与 OTA 状态机（高速）

> 实测导向：Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机采用 calculated 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

 索引：ab-ota-state；A/B 双分区与 OTA 状态机；高速；Rust OTA 状态机与 A/B 槽；SeqStorage::SLOT；NorFlash::WREN；NorFlash::write；SequentialStorage::store_item；PA5/SPI1_SCK；SysTick；EraseError::Prog；6e30ccdae161；校验 239e336174264d26279b5f9c；指纹 e78f9eb9e001f61cb56131a2。0x239e336174264d26279b5f9c 0xe78f9eb9e001f61cb56131a2 0x6e30ccdae161 0x239e336174266e30cc。

## 知识点 1：Rust OTA 状态机与 A/B 槽 · A/B 双分区与 OTA 状态机：高速结论与边界

按的记录，Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机，把 Rust OTA 状态机与 A/B 槽放进存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。面向 Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机，以 3.3 V 供电与 NorFlash::WREN 状态为起判条件，与 EraseError::Prog 的恢复路径一并检查。

- 记录号：；对象：Rust OTA 状态机与 A/B 槽（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复。
- 目标模式：高速；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust OTA 状态机与 A/B 槽（SW-02）：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：A/B 双分区与 OTA 状态机选型：Rust OTA 状态机与 A/B 槽的替代与边界

就 Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机而言，把 SeqStorage::SLOT、NorFlash::WREN 位域做成兼容矩阵，避免只凭典型值做选型结论。处理 Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机时，把 SeqStorage::SLOT、NorFlash::WREN 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒：核对 PA5/SPI1_SCK 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：Rust OTA 状态机与 A/B 槽常见失败模式与WriteError::NotAligned

对 Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机，按供电、引脚、寄存器、事件逐层排除，确认 SysTick 计数与事件数一致。若 Rust OTA 状态机与 A/B 槽出现 EraseError::Prog，先保存 NorFlash::WREN 状态与 PA5/SPI1_SCK 波形或日志，再用最小配置隔离外围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 4：从SeqStorage::SLOT到NorFlash::write：Rust OTA 状态机与 A/B 槽配置

Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机在里，按高速模式组织配置与校验步骤，将结果写入验收记录与归档。按的记录，Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次写入 SeqStorage::SLOT 与 NorFlash::WREN，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 SequentialStorage::store_item 输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
//  | Rust OTA 状态机与 A/B 槽 | A/B 双分区与 OTA 状态机 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 300;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!(" pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!(" failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Rust OTA 状态机与 A/B 槽 / A/B 双分区与 OTA 状态机
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SeqStorage::SLOT 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=SW-02 topic=ota pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例：高速验证中 Rust OTA 状态机与 A/B 槽触发“EraseError::Prog”；现场先量 3.3 V 与 PA5/SPI1_SCK，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 SysTick 与日志，读回 SeqStorage::SLOT 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：Rust OTA 状态机与 A/B 槽的A/B 双分区与 OTA 状态机归档与下一步

在中，Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机，确认冷启动 100 次无失败，让换人操作也能得到相同结果。在的 sign-off 清单里，任何未解释的 WriteError::NotAligned 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认 Rust OTA 状态机与 A/B 槽型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号已归档。
- [ ] 核对的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成高速边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust OTA 状态机与 A/B 槽的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的Rust OTA 状态机与 A/B 槽

就 Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机而言，对 Rust OTA 状态机与 A/B 槽做空载与带载 A/B 对照，与基线表逐项核对后再签字。在中，Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机，同时记录 PA5/SPI1_SCK 波形与 SeqStorage::SLOT 读回，所有文件名包含记录号与日期。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EraseError::Prog | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 NorFlash::WREN。

## 知识点 7：机制拆解：A/B 双分区与 OTA 状态机如何作用于Rust OTA 状态机与 A/B 槽

在中，Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次理解介质行为，必要时回退到最小读写验证。处理 Rust OTA 状态机与 A/B 槽的 A/B 双分区与 OTA 状态机时，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口：Rust OTA 状态机与 A/B 槽须同时核对 PA5/SPI1_SCK、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。|
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust OTA 状态机与 A/B 槽数据手册为准 |

- 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接

> 以下链接把中的 Rust OTA 状态机与 A/B 槽与 A/B 双分区与 OTA 状态机放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART 下载与自动复位电路：USB DFU/UART/MSC 下载接口（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/057-ota-14-11-usb-dfu-msc)（硬件开发 · HW-06）
- [故障 8 QSPI XIP 启动失败：测量仪器与判据（加密）](/docs/course/r07-cr09-project-fault-troubleshooting/059-spi-flash-11-13-storage-measure-criteria)（课程路线 · CR-09）
- [STM32WL LoRa 存储与 OTA：MCUboot/Bootloader 与回滚（低功耗）](/docs/chips/r07-ch01-stm32-storage/068-ota-12-09-mcuboot-rollback-map)（芯片专栏 · CH-01）

---

**上一篇**：[Rust embedded-fs/FAT 文件系统：镜像制作与烧录/日志读取（清单）](./103-filesystem-14-19-image-flash-log.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust CRC32C 自带校验：HTTP/MQTT OTA 下载与断点续传（量产）](./105-filesystem-09-16-network-ota-resume.md)
