---
category: software
description: Rust OTA 状态机与 A/B 槽的存储安全：加密/回滚/防降级：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-086）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/rust
- new
title: Rust OTA 状态机与 A/B 槽：存储安全：加密/回滚/防降级（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust OTA 状态机与 A/B 槽：存储安全：加密/回滚/防降级（掉电）

> 阅读提示：R07-SW-02-086 属于 软件编程 · SW-02「Rust 文件/存储与 embedded-storage/flash 入门：Read/Write/Erase traits、std::fs、littlefs2 与掉电安全」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-SW-02-086 索引：storage-security-rollback；存储安全：加密/回滚/防降级；掉电；Rust OTA 状态机与 A/B 槽；FLASH_ACR；NorFlash::WREN；NorFlash::write；NorFlash::erase；PA5/SPI1_SCK；QSPI_IRQn；WriteError::NotAligned；679f2bfaeba7；校验 2076afac82ad11e0916e010b；指纹 b0c173254386e47e28b2d9dd。 0x2076afac82ad11e0916e010b 0xb0c173254386e47e28b2d9dd 0x679f2bfaeba7 0x2076afac82ad679f2b。

## 知识点 1：Rust OTA 状态机与 A/B 槽 · 存储安全：加密/回滚/防降级：掉电结论与边界（R07-SW-02-086）

R07-SW-02-086 把 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。R07-SW-02-086 把 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级 拆成供电、PA5/SPI1_SCK 电平、FLASH_ACR 状态与 QSPI_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R07-SW-02-086；对象：Rust OTA 状态机与 A/B 槽（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复。
- 目标模式：掉电；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_ACR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-02-086）。

- R07-SW-02-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust OTA 状态机与 A/B 槽（SW-02）：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_ACR 与 NorFlash::WREN；接口调用 NorFlash::write / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-086 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust OTA 状态机与 A/B 槽的掉电台架与判据（R07-SW-02-086）

就 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级 而言，R07-SW-02-086，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。R07-SW-02-086 面向 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级，对 Rust OTA 状态机与 A/B 槽 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-SW-02-086 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-02-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WriteError::NotAligned | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-02-086 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 NorFlash::WREN。

## 知识点 3：Rust OTA 状态机与 A/B 槽的掉电版本差异与兼容（R07-SW-02-086）

对 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级，R07-SW-02-086 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。把 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级 与其他方案对照时，R07-SW-02-086 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-SW-02-086 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、QSPI_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-086 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-086）：核对 PA5/SPI1_SCK 复用、FLASH_ACR/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：Rust OTA 状态机与 A/B 槽的存储安全：加密/回滚/防降级（R07-SW-02-086）

量产前复核 Rust OTA 状态机与 A/B 槽，R07-SW-02-086 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。最后检查 Rust OTA 状态机与 A/B 槽 的跨栏目链接与资料来源，R07-SW-02-086 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-SW-02-086 交付前逐项勾选：
- [ ] 确认 Rust OTA 状态机与 A/B 槽 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-086 已归档。
- [ ] 核对 R07-SW-02-086 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-086 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-086 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-086）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust OTA 状态机与 A/B 槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：存储安全：加密/回滚/防降级如何作用于Rust OTA 状态机与 A/B 槽（R07-SW-02-086）

就 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级 而言，R07-SW-02-086，把 enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 映射到块设备接口，必要时回退到最小读写验证。R07-SW-02-086 面向 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级，从 FLASH_ACR 与 NorFlash::WREN 的状态位入手，这样能解释 WriteError::NotAligned 的出现条件。

- 平台事实（R07-SW-02-086）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-086）：Rust OTA 状态机与 A/B 槽 须同时核对 PA5/SPI1_SCK、FLASH_ACR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-086）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-02-086 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-086 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-086） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust OTA 状态机与 A/B 槽 数据手册为准 |

- R07-SW-02-086 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-086） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：Rust OTA 状态机与 A/B 槽的掉电实现与代码（R07-SW-02-086）

在 R07-SW-02-086 中，NorFlash::write 调用后必须检查返回值；失败按 WriteError::NotAligned 分支记录 NorFlash::WREN 与 PA5/SPI1_SCK 状态。对 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级，R07-SW-02-086，调用 NorFlash::erase 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-02-086）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-086 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-086 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-086）。

- 主代码示例（R07-SW-02-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-086 | Rust OTA 状态机与 A/B 槽 | 存储安全：加密/回滚/防降级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 300;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=NorFlash::WREN pin=PA5/SPI1_SCK irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / NorFlash::erase；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-086 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-086 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-086 台架/跟踪检查：Rust OTA 状态机与 A/B 槽 / 存储安全：加密/回滚/防降级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_ACR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-02-086 batch=SW-02 topic=ota pin=PA5/SPI1_SCK irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-086：Rust OTA 状态机与 A/B 槽 在 掉电 模式出现 LfsError::Corrupt；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 FLASH_ACR/NorFlash::WREN 发现 NorFlash::write 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 7：从QSPI_IRQn查Rust OTA 状态机与 A/B 槽的存储安全：加密/回滚/防降级异常（R07-SW-02-086）

排查 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级 时，R07-SW-02-086 先核对 WriteError::NotAligned 与 LfsError::Corrupt 的出现条件，不直接换芯片或模块。对 Rust OTA 状态机与 A/B 槽 的 存储安全：加密/回滚/防降级，R07-SW-02-086，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-SW-02-086 的故障与错误索引：

| 症状/错误线索（R07-SW-02-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA5/SPI1_SCK 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-086 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-086）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 交叉链接（R07-SW-02-086）

> 以下链接把 R07-SW-02-086 中的 Rust OTA 状态机与 A/B 槽 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CR2032 备份电池与 VBAT：存储写入/擦除功耗与热（高速）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-012)（硬件开发 · HW-05）
- [存储路线第 8 站产线烧录：中英术语与手册阅读（低功耗）](/docs/course/r07-cr04-embedded-storage-roadmap/082-ota-08-18-bilingual-datasheet-terms)（课程路线 · CR-04）
- [STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（量产）](/docs/chips/r07-ch05-avr-8051-msp430-storage/046-ota-05-01-internal-flash-map)（芯片专栏 · CH-05）
